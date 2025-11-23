import React, { useState } from 'react';

const BookingForm = ({ room, searchParams, onSubmit, onBack }) => {
    const [name, setName] = useState('');
    const [email, setEmail] = useState('');

    const handleSubmit = (e) => {
        e.preventDefault();
        onSubmit({ name, email });
    };

    return (
        <div className="widget-step">
            <h3>Complete Booking</h3>
            <p>Room: {room.number}</p>
            <p>Dates: {searchParams.checkIn} to {searchParams.checkOut}</p>

            <form onSubmit={handleSubmit}>
                <div className="form-group">
                    <label>Full Name</label>
                    <input
                        type="text"
                        value={name}
                        onChange={(e) => setName(e.target.value)}
                        required
                    />
                </div>
                <div className="form-group">
                    <label>Email</label>
                    <input
                        type="email"
                        value={email}
                        onChange={(e) => setEmail(e.target.value)}
                        required
                    />
                </div>
                <button type="submit" className="btn">Confirm Booking</button>
                <button type="button" className="btn" style={{ marginTop: '10px', backgroundColor: '#6c757d' }} onClick={onBack}>Back</button>
            </form>
        </div>
    );
};

export default BookingForm;
