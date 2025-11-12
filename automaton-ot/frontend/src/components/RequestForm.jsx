import React, {useState} from 'react';

export default function RequestForm(){
  const [form, setForm] = useState({fullname:'', organization:'', phone:'', email:'', course:'', comment:''});
  const [status, setStatus] = useState('');

  const submit = async (e) =>{
    e.preventDefault();
    setStatus('Отправка...');
    const res = await fetch((process.env.REACT_APP_API_URL||'http://localhost:8000') + '/api/requests',{
      method:'POST',
      headers:{'Content-Type':'application/json'},
      body: JSON.stringify(form)
    });
    if(res.ok){
      setStatus('Заявка отправлена!');
      setForm({fullname:'', organization:'', phone:'', email:'', course:'', comment:''});
    } else {
      setStatus('Ошибка при отправке');
    }
  }

  return (
    <form onSubmit={submit} style={{display:'grid', gap:8}}>
      <input required placeholder="ФИО" value={form.fullname} onChange={e=>setForm({...form, fullname:e.target.value})} />
      <input required placeholder="Организация" value={form.organization} onChange={e=>setForm({...form, organization:e.target.value})} />
      <input placeholder="Телефон" value={form.phone} onChange={e=>setForm({...form, phone:e.target.value})} />
      <input placeholder="Email" value={form.email} onChange={e=>setForm({...form, email:e.target.value})} />
      <input required placeholder="Курс" value={form.course} onChange={e=>setForm({...form, course:e.target.value})} />
      <textarea placeholder="Комментарий" value={form.comment} onChange={e=>setForm({...form, comment:e.target.value})} />
      <button type="submit">Отправить</button>
      <div>{status}</div>
    </form>
  )
}
