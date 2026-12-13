import React from 'react';
// Importa header e footer se sono componenti separati
import Header from './Header'; 
import Footer from './Footer';
import {Navigate, Outlet} from 'react-router-dom';

export default function GuestLayout({ children }) {
  if(sessionStorage.getItem('token')){
    return <Navigate to="/restaurants/list" replace />;
  }
  return (
    <div className="flex flex-col min-h-screen">
      {/* Header fisso del vecchio layout Laravel */}
      <Header showNav={false} />

      {/* Contenuto dinamico della pagina (il vecchio @yield) */}
      <main className="flex-grow container mx-auto p-4">
        <Outlet />
      </main>

      {/* Footer fisso */}
      <Footer />
    </div>
  );
}