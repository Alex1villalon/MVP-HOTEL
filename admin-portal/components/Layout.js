import Link from 'next/link';
import { useRouter } from 'next/router';

export default function Layout({ children }) {
    const router = useRouter();

    const isActive = (path) => router.pathname === path ? 'active' : '';

    return (
        <div className="layout">
            <aside className="sidebar">
                <h1>Hotel Admin</h1>
                <nav>
                    <Link href="/" className={`nav-link ${isActive('/')}`}>
                        Dashboard
                    </Link>
                    <Link href="/reservations" className={`nav-link ${isActive('/reservations')}`}>
                        Reservations
                    </Link>
                    <Link href="/rooms" className={`nav-link ${isActive('/rooms')}`}>
                        Rooms
                    </Link>
                </nav>
            </aside>
            <main className="main-content">
                {children}
            </main>
        </div>
    );
}
