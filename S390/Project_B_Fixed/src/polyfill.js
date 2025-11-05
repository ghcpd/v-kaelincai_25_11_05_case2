// Simulate an optional polyfill that may be blocked; for B it should be non-essential
// We'll throw here to simulate blockage
throw new Error('Polyfill blocked in this environment');
