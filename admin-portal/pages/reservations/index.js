import { useState, useEffect } from 'react';
import Layout from '../../components/Layout';
import { api } from '../../lib/api';
import Link from 'next/link';

export default function Reservations() {
    const [reservations, setReservations] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        // Mock data for MVP if API is not reachable or empty
        // In real app, we would fetch from API
        // api.getReservations().then(setReservations).catch(console.error).finally(() => setLoading(false));

        // Simulating API call
        setTimeout(() => {
            setReservations([
                { id: '1', guest_name: 'John Doe', check_in: '2023-11-25', check_out: '2023-11-28', status: 'confirmed', total_price: 300 },
                { id: '2', guest_name: 'Jane Smith', check_in: '2023-11-26', check_out: '2023-11-27', status: 'pending', total_price: 150 },
            ]);
            setLoading(false);
        }, 500);
    }, []);

    return (
        <Layout>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
                <h2>Reservations</h2>
                <button className="btn btn-primary">New Reservation</button>
            </div>

            <div className="card">
                {loading ? (
                    <p>Loading...</p>
                ) : (
                    <table className="table">
                        <thead>
                            <tr>
                                <th>Guest</th>
                                <th>Check-in</th>
                                <th>Check-out</th>
                                <th>Status</th>
                                <th>Total</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody>
                            {reservations.map((res) => (
                                <tr key={res.id}>
                                    <td>{res.guest_name}</td>
                                    <td>{res.check_in}</td>
                                    <td>{res.check_out}</td>
                                    <td>
                                        <span className={`badge ${res.status}`}>{res.status}</span>
                                    </td>
                                    <td>${res.total_price}</td>
                                    <td>
                                        <Link href={`/reservations/${res.id}`} style={{ color: '#0070f3', textDecoration: 'none' }}>
                                            View
                                        </Link>
                                    </td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                )}
            </div>
        </Layout>
    );
}
