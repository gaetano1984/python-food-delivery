import { useContext } from "react";
import {Link, NavLink, useNavigate} from "react-router-dom";
import {CartContext} from "../context/CartContext";
import api from "../api";

export default function Header({showNav=true}){
    const linkClass = ({isActive}) => isActive ? "font-semibold text-blue-600" : "text-gray-600 hover:text-blue-600";

    const {clearCart} = useContext(CartContext);
    const navigate = useNavigate();
    const logout = () => {
        // cancella il token anche sul server; la sessione nel browser si chiude comunque, anche se la chiamata fallisce
        api.post('/user/logout')
        .catch((e) => console.log(e.response?.data))
        .finally(() => {
            sessionStorage.removeItem('token');
            clearCart();
            navigate('/login');
        });
    }

    return (
        <header className="border-b border-gray-300">
            <div className="max-w-6xl mx-auto p-4 flex items-center justify-between">
                <Link to="/restaurants/list" className="text-xl font-bold">Food Delivery</Link>
                {showNav && (<nav className="flex items-center gap-6">
                    <NavLink to="/restaurants/list" className={linkClass}>Ristoranti</NavLink>
                    <NavLink to="/account" className={linkClass}>Area personale</NavLink>
                    <button onClick={logout} className="cursor-pointer text-gray-600 hover:text-blue-600">Esci</button>
                </nav>)}
            </div>
        </header>
    )
}