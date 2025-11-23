import React, { useState } from 'react';

const AvailabilitySearch = ({ onSearch }) => {
    const [checkIn, setCheckIn] = useState('');
    const [checkOut, setCheckOut] = useState('');

    const handleSubmit = (e) => {
        e.preventDefault();
        onSearch({ checkIn, checkOut });
    };

    return (
        <div className="widget-step">
            <h3>Check Availability</h3>
            <form onSubmit={handleSubmit}>
                <div className="form-group">
                    <label>Check-in</label>
                    <input
                        type="date"
                        value={checkIn}
                        onChange={(e) => setCheckIn(e.target.value)}
                        required
                    />
                </div>
                <div className="form-group">
                    <label>Check-out</label>
                    <input
                        type="date"
                        value={checkOut}
                        onChange={(e) => setCheckOut(e.target.value)}
                        required
                    />
                </div>
                <button type="submit" className="btn">Search</button>
            </form>
        </div>
    );
};

export default AvailabilitySearch;
