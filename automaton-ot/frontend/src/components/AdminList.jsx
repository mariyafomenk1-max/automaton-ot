import React, {useEffect, useState} from 'react';

export default function AdminList(){
  const [items, setItems] = useState([]);
  useEffect(()=>{fetchList()},[])
  const fetchList = async ()=>{ 
    const res = await fetch((process.env.REACT_APP_API_URL||'http://localhost:8000') + '/api/requests');
    const data = await res.json();
    setItems(data);
  }
  return (
    <div>
      <button onClick={fetchList}>Обновить</button>
      <table style={{width:'100%', borderCollapse:'collapse', marginTop:10}}>
        <thead><tr><th>ID</th><th>ФИО</th><th>Орг</th><th>Курс</th><th>Когда</th><th>PDF</th></tr></thead>
        <tbody>
          {items.map(it=> (
            <tr key={it.id} style={{borderTop:'1px solid #ddd'}}>
              <td>{it.id}</td>
              <td>{it.fullname}</td>
              <td>{it.organization}</td>
              <td>{it.course}</td>
              <td>{new Date(it.created_at).toLocaleString()}</td>
              <td>{it.pdf_path ? <a href={"/"+it.pdf_path} target="_blank" rel="noreferrer">PDF</a> : '-'}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
