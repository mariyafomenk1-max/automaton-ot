import React from 'react';
import RequestForm from './components/RequestForm';
import AdminList from './components/AdminList';

export default function App(){
  return (
    <div style={{maxWidth:900, margin:'20px auto', fontFamily:'Arial, sans-serif'}}>
      <h1>Автомат-ОТ — MVP</h1>
      <p>Форма подачи заявки</p>
      <RequestForm />
      <hr />
      <h2>Админ: список заявок</h2>
      <AdminList />
    </div>
  )
}
