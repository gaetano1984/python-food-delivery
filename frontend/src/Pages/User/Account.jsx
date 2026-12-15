import { useState, useEffect } from "react";
import api from '../../api';

const tabs = [
    {id: 'info', label: 'Info'},
    {id: 'ordini', label: 'Ordini'},
];

const formatDate = (date) => new Date(date + 'Z').toLocaleString('it-IT', {dateStyle: 'short', timeStyle: 'short'});
const formatPrice = (price) => Number(price).toLocaleString('it-IT', {style: 'currency', currency: 'EUR'});

export default function Account(){
    const [activeTab, setActive] = useState('info');
    const [orders, setOrders] = useState([]);
    const [user, setUser] = useState(null);

    useEffect(() => {
        api.get('/user/getorder')
        .then((res) => {
            setOrders(res.data.orders)
        })
        .catch((e) => {
            console.log(e.response?.data)
            alert("Utenza non valida")
        });
        api.get('/user/me')
        .then((res) => {
            setUser(res.data.user)
        })
        .catch((e) => {
            console.log(e.response?.data)
            alert("Utenza non valida")
        })
    }, []);

    const tabClass = (id) => "w-full p-2 py-4 text-center font-bold border border-blue-300 cursor-pointer transition-all duration-300 "
        + (activeTab === id ? "bg-blue-300 text-white" : "bg-white text-blue-600");

    return (
        <div className="max-w-4xl mx-auto mt-5">
            <h1 className="text-2xl font-bold mb-4">Area personale</h1>
            <ul className="flex">
                {tabs.map((tab) => (
                    <li key={tab.id} className="flex-1">
                        <button onClick={() => setActive(tab.id)} className={tabClass(tab.id)}>{tab.label}</button>
                    </li>
                ))}
            </ul>
            <div className="border border-blue-300 p-4">
                {activeTab === 'info' && (
                    <div>
                        Utente: 
                        <ul>
                            <li>Nome: {user?.name}</li>
                            <li>Cognome: {user?.lastname}</li>
                            <li>Email: {user?.email}</li>
                        </ul>
                    </div>
                )}

                {activeTab === 'ordini' && (
                    orders?.length ===0 ? (
                            <div>Attenzione: non hai mai effettuato ordini</div>
                        ) : (
                            <div>
                                <table className="w-full border-collapse border border-blue-300">
                                    <thead>
                                        <tr className="bg-blue-50 text-left">
                                            <th className="border border-blue-300 px-4 py-3">ID</th>
                                            <th className="border border-blue-300 px-4 py-3">Stato</th>
                                            <th className="border border-blue-300 px-4 py-3">Piatti</th>
                                            <th className="border border-blue-300 px-4 py-3">Ristorante</th>
                                            <th className="border border-blue-300 px-4 py-3">Data</th>
                                            <th className="border border-blue-300 px-4 py-3">Totale</th>
                                        </tr>
                                    </thead>
                                    <tbody>
                                        {
                                            orders.map((order) => {
                                                return (
                                                    <tr key={order.id}>
                                                        <td className="border border-blue-300 px-4 py-3 align-top">{order.id}</td>
                                                        <td className="border border-blue-300 px-4 py-3 align-top">{order.status}</td>
                                                        <td className="border border-blue-300 px-4 py-3 align-top">
                                                            <ul>
                                                                {
                                                                    order.dishes.map((dish) => (
                                                                        <li key={dish.id_dish}>{dish.name}: {dish.quantity}x{formatPrice(dish.price)}</li>
                                                                    ))
                                                                }
                                                            </ul>
                                                        </td>
                                                        <td className="border border-blue-300 px-4 py-3 align-top">{order.restaurant}</td>
                                                        <td className="border border-blue-300 px-4 py-3 align-top">{formatDate(order.order_date)}</td>
                                                        <td className="border border-blue-300 px-4 py-3 align-top text-right">{formatPrice(order.total)}</td>
                                                    </tr>
                                                )
                                            })
                                        }
                                    </tbody>
                                </table>
                            </div>
                        )
                    )}
            </div>
        </div>
    );
}