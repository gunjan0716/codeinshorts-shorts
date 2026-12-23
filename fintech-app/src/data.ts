export type Txn = { id: number; title: string; paise: number; date: string };

export type Service = {
  id: string;
  name: string;
  icon: string;
  color: string;
  label: string; // what the user must type
  digits: number; // how long it must be (0 = any text)
};

export const services: Service[] = [
  { id: 'send', name: 'Send Money', icon: 'send', color: '#6C5CE7',
    label: 'Mobile number', digits: 10 },
  { id: 'recharge', name: 'Recharge', icon: 'smartphone', color: '#00B8D9',
    label: 'Mobile number', digits: 10 },
  { id: 'electric', name: 'Electricity', icon: 'zap', color: '#FFB020',
    label: 'Consumer number', digits: 9 },
  { id: 'dth', name: 'DTH', icon: 'tv', color: '#FF6B6B',
    label: 'Subscriber ID', digits: 10 },
  { id: 'water', name: 'Water', icon: 'droplet', color: '#3FA9F5',
    label: 'Connection number', digits: 8 },
  { id: 'internet', name: 'Broadband', icon: 'wifi', color: '#2ED573',
    label: 'Account number', digits: 8 },
  { id: 'card', name: 'Credit Card', icon: 'credit-card', color: '#E84393',
    label: 'Last 4 digits', digits: 4 },
  { id: 'loan', name: 'Loan EMI', icon: 'home', color: '#A29BFE',
    label: 'Loan number', digits: 8 },
];

export const firstTxns: Txn[] = [
  { id: 1, title: 'Salary', paise: 5500000, date: 'Today' },
  { id: 2, title: 'Grocery store', paise: -84500, date: 'Yesterday' },
  { id: 3, title: 'Movie tickets', paise: -60000, date: 'Monday' },
];

// Keep money in paise (whole numbers). 0.1 + 0.2 is not 0.3 in JavaScript.
export const rupees = (paise: number) =>
  '₹' + (Math.abs(paise) / 100).toLocaleString('en-IN', { minimumFractionDigits: 2 });
