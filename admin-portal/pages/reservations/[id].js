import { useRouter } from 'next/router';
import Layout from '../../components/Layout';

export default function ReservationDetail() {
    const router = useRouter();
    const { id } = router.query;

    return (
        <Layout>
            <h2>Reservation Detail</h2>
            <div className="card">
                <p><strong>ID:</strong> {id}</p>
                <p>Details would be fetched here...</p>
                <button className="btn" onClick={() => router.back()}>Back</button>
            </div>
        </Layout>
    );
}
