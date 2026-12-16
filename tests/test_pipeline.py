import sys
import sqlite3
from pathlib import Path
import pandas as pd
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from src.transform import transform_data
from src.load import load_to_sqlite
from src.validate import validate_data

def datasets():
    return {
        'customers':pd.DataFrame([[1,'Demo','demo@example.com','Jeddah','M','2026-01-01']],columns=['customer_id','full_name','email','city','gender','registration_date']),
        'products':pd.DataFrame([[1,'Demo product','Demo',10]],columns=['product_id','product_name','category','price']),
        'orders':pd.DataFrame([[1,1,1,2,'2026-01-02'],[2,999,1,1,'2026-01-02'],[3,1,1,-1,'2026-01-02']],columns=['order_id','customer_id','product_id','quantity','order_date']),
        'returns':pd.DataFrame([[1,1,'Demo'],[2,2,'Orphan']],columns=['return_id','order_id','reason']),
    }

def test_cleaning_enforces_relationships_and_views(tmp_path):
    cleaned=transform_data(datasets(),tmp_path/'processed')
    assert cleaned['orders'].order_id.tolist()==[1]
    assert cleaned['returns'].return_id.tolist()==[1]
    db=tmp_path/'retail.db'
    load_to_sqlite(cleaned,db)
    with sqlite3.connect(db) as conn:
        assert not conn.execute('PRAGMA foreign_key_check').fetchall()
        assert conn.execute('SELECT gross_revenue,net_revenue FROM monthly_sales').fetchone()==(20.,0.)
        assert conn.execute('SELECT COUNT(*) FROM order_sales').fetchone()[0]==1

def test_failed_snapshot_does_not_replace_previous_database(tmp_path):
    data=transform_data(datasets(),tmp_path/'processed')
    db=tmp_path/'retail.db'
    load_to_sqlite(data,db)
    before=db.read_bytes()
    data['orders'].loc[:,'customer_id']=999
    with pytest.raises(sqlite3.IntegrityError):
        load_to_sqlite(data,db)
    assert db.read_bytes()==before

def test_schema_and_conflicting_primary_keys(tmp_path):
    data=datasets()
    with pytest.raises(ValueError,match='missing columns'):
        validate_data({**data,'products':data['products'].drop(columns='price')})
    data['products']=pd.concat([data['products'],data['products'].assign(price=99)])
    with pytest.raises(ValueError,match='conflicting'):
        transform_data(data,tmp_path/'processed')
