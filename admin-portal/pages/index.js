import Layout from '../components/Layout';

export default function Dashboard() {
    return (
        <Layout>
            <h2>Dashboard</h2>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '20px' }}>
                <div className="card">
                    <h3>Today's Arrivals</h3>
                    <p style={{ fontSize: '2rem', fontWeight: 'bold' }}>5</p>
                </div>
                <div className="card">
                    <h3>Today's Departures</h3>
                    <p style={{ fontSize: '2rem', fontWeight: 'bold' }}>3</p>
                </div>
                <div className="card">
                    <h3>Occupancy</h3>
                    <p style={{ fontSize: '2rem', fontWeight: 'bold' }}>85%</p>
                </div>
                <div className="card">
                    <h3>Revenue (Today)</h3>
                    <p style={{ fontSize: '2rem', fontWeight: 'bold' }}>$1,250</p>
                </div>
            </div>
        </Layout>
    );
}
