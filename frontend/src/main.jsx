import React from 'react'
import ReactDOM from 'react-dom/client'
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import Register from './Pages/Auth/Register.jsx' // Importa il tuo vecchio componente
import Login from './Pages/Auth/Login.jsx' // Importa il tuo vecchio componente
import RestaurantList from './Pages/Restaurants/RestaurantList.jsx' // Importa il tuo vecchio componente
import Restaurant from './Pages/Restaurants/[id].jsx' // Importa il tuo vecchio componente
import Ok from './Pages/Payments/Ok.jsx'
import Ko from './Pages/Payments/Ko.jsx'
import './app.css';
import { CartProvider } from './context/CartContext.jsx';
import MainLayout from './Layouts/MainLayout.jsx';
import GuestLayout from './Layouts/GuestLayout.jsx';
import Account from './Pages/User/Account.jsx';

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <BrowserRouter>
      <CartProvider>
        <Routes>
          <Route element={<GuestLayout />}>
            <Route path="/register" element={<Register />} />
            <Route path="/login" element={<Login />} />  
          </Route>
          <Route element={<MainLayout />}>
            <Route path="/account" element={<Account />} /> 
            <Route path="/" element={<RestaurantList /> } />
            <Route path="/restaurants/list" element={<RestaurantList /> } />
            <Route path="/restaurants/:id" element={<Restaurant /> } />
            <Route path="/payments/ok" element={<Ok /> } />
            <Route path="/payments/ko" element={<Ko /> } />
          </Route>          
        </Routes>
      </CartProvider>      
    </BrowserRouter>
  </React.StrictMode>,
)