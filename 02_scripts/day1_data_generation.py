"""
Meridian Industries Ltd — Day 1 Data Generation
=================================================
Generates all master data, transaction data, and SQLite database
for the OTC-to-RTR Finance Operations project.

Seed: 42 (reproducible)
Period: October 2024 (Month 7 of FY 2024-25)
"""

import pandas as pd
import numpy as np
import sqlite3
import random
import os
from datetime import datetime, timedelta

# Reproducibility
random.seed(42)
np.random.seed(42)

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '01_data')
DB_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '03_workbook')
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(DB_DIR, exist_ok=True)

print("=" * 60)
print("MERIDIAN INDUSTRIES LTD — DATA GENERATION")
print("=" * 60)

# ============================================================
# 1. CHART OF ACCOUNTS
# ============================================================
print("\n[1/13] Generating Chart of Accounts...")

coa_data = [
    # Assets (1000-1999)
    ('1000', 'Cash at Bank - Barclays', 'Asset', 'Current Asset', 'Balance Sheet'),
    ('1010', 'Cash at Bank - HSBC', 'Asset', 'Current Asset', 'Balance Sheet'),
    ('1020', 'Petty Cash', 'Asset', 'Current Asset', 'Balance Sheet'),
    ('1100', 'Accounts Receivable - Trade', 'Asset', 'Current Asset', 'Balance Sheet'),
    ('1110', 'Accounts Receivable - Intercompany', 'Asset', 'Current Asset', 'Balance Sheet'),
    ('1120', 'Allowance for Doubtful Debts', 'Asset', 'Current Asset', 'Balance Sheet'),
    ('1200', 'Inventory - Raw Materials', 'Asset', 'Current Asset', 'Balance Sheet'),
    ('1210', 'Inventory - Work in Progress', 'Asset', 'Current Asset', 'Balance Sheet'),
    ('1220', 'Inventory - Finished Goods', 'Asset', 'Current Asset', 'Balance Sheet'),
    ('1300', 'Prepaid Expenses', 'Asset', 'Current Asset', 'Balance Sheet'),
    ('1310', 'VAT Receivable', 'Asset', 'Current Asset', 'Balance Sheet'),
    ('1400', 'Property Plant & Equipment', 'Asset', 'Non-Current Asset', 'Balance Sheet'),
    ('1410', 'Accumulated Depreciation', 'Asset', 'Non-Current Asset', 'Balance Sheet'),
    ('1500', 'Intangible Assets', 'Asset', 'Non-Current Asset', 'Balance Sheet'),
    # Liabilities (2000-2999)
    ('2000', 'Accounts Payable - Trade', 'Liability', 'Current Liability', 'Balance Sheet'),
    ('2010', 'Accounts Payable - Intercompany', 'Liability', 'Current Liability', 'Balance Sheet'),
    ('2100', 'Accrued Expenses', 'Liability', 'Current Liability', 'Balance Sheet'),
    ('2110', 'Accrued Payroll', 'Liability', 'Current Liability', 'Balance Sheet'),
    ('2200', 'VAT Payable', 'Liability', 'Current Liability', 'Balance Sheet'),
    ('2300', 'Short-term Borrowings', 'Liability', 'Current Liability', 'Balance Sheet'),
    ('2400', 'Deferred Revenue', 'Liability', 'Current Liability', 'Balance Sheet'),
    ('2500', 'Long-term Debt', 'Liability', 'Non-Current Liability', 'Balance Sheet'),
    ('2600', 'Provision for Warranties', 'Liability', 'Non-Current Liability', 'Balance Sheet'),
    # Equity (3000-3999)
    ('3000', 'Share Capital', 'Equity', 'Equity', 'Balance Sheet'),
    ('3100', 'Retained Earnings', 'Equity', 'Equity', 'Balance Sheet'),
    ('3200', 'Other Reserves', 'Equity', 'Equity', 'Balance Sheet'),
    # Revenue (4000-4999)
    ('4000', 'Revenue - Aerospace', 'Revenue', 'Operating Revenue', 'Income Statement'),
    ('4010', 'Revenue - Automotive', 'Revenue', 'Operating Revenue', 'Income Statement'),
    ('4020', 'Revenue - Industrial', 'Revenue', 'Operating Revenue', 'Income Statement'),
    ('4100', 'Revenue - Service & Maintenance', 'Revenue', 'Operating Revenue', 'Income Statement'),
    ('4200', 'Early Payment Discounts Received', 'Revenue', 'Other Income', 'Income Statement'),
    ('4900', 'Sales Returns & Allowances', 'Revenue', 'Contra Revenue', 'Income Statement'),
    # COGS (5000-5999)
    ('5000', 'Cost of Goods Sold - Materials', 'Expense', 'COGS', 'Income Statement'),
    ('5100', 'Cost of Goods Sold - Labour', 'Expense', 'COGS', 'Income Statement'),
    ('5200', 'Cost of Goods Sold - Overhead', 'Expense', 'COGS', 'Income Statement'),
    ('5300', 'Freight & Shipping', 'Expense', 'COGS', 'Income Statement'),
    # Operating Expenses (6000-6999)
    ('6000', 'Salaries & Wages', 'Expense', 'Operating Expense', 'Income Statement'),
    ('6100', 'Employee Benefits', 'Expense', 'Operating Expense', 'Income Statement'),
    ('6200', 'Rent & Rates', 'Expense', 'Operating Expense', 'Income Statement'),
    ('6300', 'Utilities', 'Expense', 'Operating Expense', 'Income Statement'),
    ('6400', 'Insurance', 'Expense', 'Operating Expense', 'Income Statement'),
    ('6500', 'Professional Fees', 'Expense', 'Operating Expense', 'Income Statement'),
    ('6600', 'Depreciation Expense', 'Expense', 'Operating Expense', 'Income Statement'),
    ('6700', 'Office Supplies & IT', 'Expense', 'Operating Expense', 'Income Statement'),
    ('6800', 'Travel & Entertainment', 'Expense', 'Operating Expense', 'Income Statement'),
    ('6900', 'Marketing & Advertising', 'Expense', 'Operating Expense', 'Income Statement'),
    # Other (7000-8999)
    ('7000', 'Interest Expense', 'Expense', 'Finance Cost', 'Income Statement'),
    ('7100', 'Interest Income', 'Revenue', 'Finance Income', 'Income Statement'),
    ('7200', 'Foreign Exchange Gains/Losses', 'Expense', 'Finance Cost', 'Income Statement'),
    ('7300', 'Bank Charges', 'Expense', 'Finance Cost', 'Income Statement'),
    ('8000', 'Corporation Tax', 'Expense', 'Tax', 'Income Statement'),
    # Suspense / Control
    ('9000', 'Suspense Account', 'Asset', 'Control', 'Balance Sheet'),
    ('9100', 'Intercompany Control', 'Asset', 'Control', 'Balance Sheet'),
    ('9200', 'Cash Clearing', 'Asset', 'Control', 'Balance Sheet'),
    ('9300', 'GR/IR Clearing', 'Asset', 'Control', 'Balance Sheet'),
]

coa_df = pd.DataFrame(coa_data, columns=['account_code', 'account_name', 'account_type', 'sub_type', 'statement'])
coa_df.to_csv(os.path.join(DATA_DIR, 'chart_of_accounts.csv'), index=False)
print(f"   → {len(coa_df)} accounts created")

# ============================================================
# 2. CUSTOMERS
# ============================================================
print("\n[2/13] Generating Customers...")

customers_data = [
    # UK Customers (15)
    ('C001', 'Airbus UK Ltd', 'Aerospace', 'UK', 'GBP', 'Net 45', 850000, 'Priya Sharma'),
    ('C002', 'Rolls-Royce Holdings plc', 'Aerospace', 'UK', 'GBP', 'Net 60', 920000, 'Priya Sharma'),
    ('C003', 'BAE Systems plc', 'Aerospace', 'UK', 'GBP', 'Net 45', 780000, 'Priya Sharma'),
    ('C004', 'Jaguar Land Rover Ltd', 'Automotive', 'UK', 'GBP', 'Net 30', 650000, 'David Okonkwo'),
    ('C005', 'BMW Mini Plant Oxford', 'Automotive', 'UK', 'GBP', 'Net 30', 540000, 'David Okonkwo'),
    ('C006', 'Honda UK Manufacturing', 'Automotive', 'UK', 'GBP', 'Net 30', 420000, 'David Okonkwo'),
    ('C007', 'GKN Aerospace', 'Aerospace', 'UK', 'GBP', 'Net 45', 380000, 'Priya Sharma'),
    ('C008', 'Meggitt plc', 'Aerospace', 'UK', 'GBP', 'Net 45', 290000, 'Priya Sharma'),
    ('C009', 'Renishaw plc', 'Industrial', 'UK', 'GBP', 'Net 30', 310000, 'Elena Vasquez'),
    ('C010', 'Siemens Gamesa UK', 'Industrial', 'UK', 'GBP', 'Net 30', 275000, 'Elena Vasquez'),
    ('C011', 'Spirit AeroSystems UK', 'Aerospace', 'UK', 'GBP', 'Net 45', 340000, 'Priya Sharma'),
    ('C012', 'Aston Martin Lagonda', 'Automotive', 'UK', 'GBP', 'Net 30', 180000, 'David Okonkwo'),
    ('C013', 'McLaren Automotive', 'Automotive', 'UK', 'GBP', 'Net 30', 195000, 'David Okonkwo'),
    ('C014', 'Caterpillar UK', 'Industrial', 'UK', 'GBP', 'Net 30', 220000, 'Elena Vasquez'),
    ('C015', 'JCB Ltd', 'Industrial', 'UK', 'GBP', 'Net 30', 260000, 'Elena Vasquez'),
    # EU Customers (10)
    ('C016', 'Airbus SE Hamburg', 'Aerospace', 'Germany', 'EUR', 'Net 60', 480000, 'Priya Sharma'),
    ('C017', 'Safran SA', 'Aerospace', 'France', 'EUR', 'Net 60', 410000, 'Priya Sharma'),
    ('C018', 'Volkswagen AG', 'Automotive', 'Germany', 'EUR', 'Net 45', 520000, 'David Okonkwo'),
    ('C019', 'Stellantis NV', 'Automotive', 'Netherlands', 'EUR', 'Net 45', 350000, 'David Okonkwo'),
    ('C020', 'Leonardo SpA', 'Aerospace', 'Italy', 'EUR', 'Net 60', 290000, 'Priya Sharma'),
    ('C021', 'Thales Group', 'Aerospace', 'France', 'EUR', 'Net 60', 310000, 'Priya Sharma'),
    ('C022', 'Renault Group', 'Automotive', 'France', 'EUR', 'Net 45', 280000, 'David Okonkwo'),
    ('C023', 'Bosch GmbH', 'Industrial', 'Germany', 'EUR', 'Net 45', 340000, 'Elena Vasquez'),
    ('C024', 'SKF AB', 'Industrial', 'Sweden', 'SEK', 'Net 30', 190000, 'Elena Vasquez'),
    ('C025', 'Fiat Industrial', 'Automotive', 'Italy', 'EUR', 'Net 45', 225000, 'David Okonkwo'),
    # Rest of World (3)
    ('C026', 'Boeing Company', 'Aerospace', 'USA', 'USD', 'Net 60', 680000, 'Priya Sharma'),
    ('C027', 'Tata Motors Ltd', 'Automotive', 'India', 'USD', 'Net 45', 320000, 'David Okonkwo'),
    ('C028', 'Mitsubishi Heavy Industries', 'Industrial', 'Japan', 'USD', 'Net 60', 250000, 'Elena Vasquez'),
]

cust_df = pd.DataFrame(customers_data, columns=[
    'customer_id', 'customer_name', 'segment', 'country', 'currency',
    'payment_terms', 'annual_revenue_gbp', 'account_manager'
])
cust_df.to_csv(os.path.join(DATA_DIR, 'customers.csv'), index=False)
print(f"   → {len(cust_df)} customers (15 UK, 10 EU, 3 RoW)")

# ============================================================
# 3. SUPPLIERS
# ============================================================
print("\n[3/13] Generating Suppliers...")

suppliers_data = [
    ('S001', 'Sheffield Steel Corp', 'Raw Materials - Steel', 'UK', 'GBP', 'Net 30', '2/10 Net 30', 'Preferred'),
    ('S002', 'Birmingham Metals Ltd', 'Raw Materials - Aluminium', 'UK', 'GBP', 'Net 30', '2/10 Net 30', 'Preferred'),
    ('S003', 'ThyssenKrupp Materials UK', 'Raw Materials - Specialty Alloys', 'Germany', 'EUR', 'Net 45', '1.5/15 Net 45', 'Strategic'),
    ('S004', 'Sandvik Coromant', 'Tooling & Consumables', 'Sweden', 'SEK', 'Net 30', 'None', 'Preferred'),
    ('S005', 'Mitutoyo UK Ltd', 'Quality & Inspection Equipment', 'UK', 'GBP', 'Net 30', 'None', 'Standard'),
    ('S006', 'Heidenhain GmbH', 'CNC Controls & Encoders', 'Germany', 'EUR', 'Net 45', '1/10 Net 45', 'Strategic'),
    ('S007', 'Castrol Industrial', 'Lubricants & Coolants', 'UK', 'GBP', 'Net 30', '2/10 Net 30', 'Preferred'),
    ('S008', 'BOC Industrial Gases', 'Industrial Gases', 'UK', 'GBP', 'Net 30', 'None', 'Standard'),
    ('S009', 'RS Components', 'MRO & Electrical', 'UK', 'GBP', 'Net 30', 'None', 'Standard'),
    ('S010', 'Grainger UK', 'MRO & Safety', 'UK', 'GBP', 'Net 30', 'None', 'Standard'),
    ('S011', 'DHL Supply Chain UK', 'Logistics & Freight', 'UK', 'GBP', 'Net 15', 'None', 'Preferred'),
    ('S012', 'Kuehne + Nagel', 'International Freight', 'Switzerland', 'EUR', 'Net 30', 'None', 'Standard'),
    ('S013', 'BDO LLP', 'Audit & Advisory', 'UK', 'GBP', 'Net 30', 'None', 'Standard'),
    ('S014', 'Deloitte LLP', 'Tax Advisory', 'UK', 'GBP', 'Net 30', 'None', 'Standard'),
    ('S015', 'Marsh Insurance', 'Insurance Services', 'UK', 'GBP', 'Net 30', 'None', 'Standard'),
    ('S016', 'Siemens Digital Industries', 'CAD/CAM Software', 'Germany', 'EUR', 'Net 45', 'None', 'Strategic'),
    ('S017', 'SAP UK Ltd', 'ERP Licensing & Support', 'UK', 'GBP', 'Net 30', 'None', 'Strategic'),
    ('S018', 'Renishaw Calibration', 'Calibration Services', 'UK', 'GBP', 'Net 30', 'None', 'Standard'),
    ('S019', 'National Grid Energy', 'Energy Supply', 'UK', 'GBP', 'Net 15', 'None', 'Standard'),
    ('S020', 'Bristol Water', 'Water Supply', 'UK', 'GBP', 'Net 15', 'None', 'Standard'),
    ('S021', 'Cleanaway Environmental', 'Waste Management', 'UK', 'GBP', 'Net 30', 'None', 'Standard'),
    ('S022', 'Metalform Engineering', 'Subcontract Machining', 'UK', 'GBP', 'Net 30', '2/10 Net 30', 'Preferred'),
    ('S023', 'Precision Coatings Ltd', 'Surface Treatment', 'UK', 'GBP', 'Net 30', 'None', 'Standard'),
    ('S024', 'Elite Tool & Die', 'Tooling Manufacture', 'UK', 'GBP', 'Net 30', '1.5/10 Net 30', 'Preferred'),
    ('S025', 'Acme Packaging Solutions', 'Packaging Materials', 'UK', 'GBP', 'Net 30', 'None', 'Standard'),
]

supp_df = pd.DataFrame(suppliers_data, columns=[
    'supplier_id', 'supplier_name', 'category', 'country', 'currency',
    'payment_terms', 'discount_terms', 'tier'
])
supp_df.to_csv(os.path.join(DATA_DIR, 'suppliers.csv'), index=False)
print(f"   → {len(supp_df)} suppliers across {supp_df['category'].nunique()} categories")

# ============================================================
# 4. OPENING BALANCES (as at 30 Sep 2024)
# ============================================================
print("\n[4/13] Generating Opening Balances...")

opening_balances = [
    ('1000', 2850000.00, 0, 'Cash at Bank - Barclays'),
    ('1010', 1420000.00, 0, 'Cash at Bank - HSBC'),
    ('1020', 5000.00, 0, 'Petty Cash'),
    ('1100', 1530000.00, 0, 'Accounts Receivable - Trade'),
    ('1110', 245000.00, 0, 'Accounts Receivable - Intercompany'),
    ('1120', 0, 76500.00, 'Allowance for Doubtful Debts'),
    ('1200', 980000.00, 0, 'Inventory - Raw Materials'),
    ('1210', 420000.00, 0, 'Inventory - Work in Progress'),
    ('1220', 650000.00, 0, 'Inventory - Finished Goods'),
    ('1300', 185000.00, 0, 'Prepaid Expenses'),
    ('1310', 142000.00, 0, 'VAT Receivable'),
    ('1400', 8500000.00, 0, 'Property Plant & Equipment'),
    ('1410', 0, 3200000.00, 'Accumulated Depreciation'),
    ('1500', 350000.00, 0, 'Intangible Assets'),
    ('2000', 0, 1180000.00, 'Accounts Payable - Trade'),
    ('2010', 0, 165000.00, 'Accounts Payable - Intercompany'),
    ('2100', 0, 320000.00, 'Accrued Expenses'),
    ('2110', 0, 485000.00, 'Accrued Payroll'),
    ('2200', 0, 268000.00, 'VAT Payable'),
    ('2300', 0, 500000.00, 'Short-term Borrowings'),
    ('2400', 0, 95000.00, 'Deferred Revenue'),
    ('2500', 0, 2200000.00, 'Long-term Debt'),
    ('2600', 0, 125000.00, 'Provision for Warranties'),
    ('3000', 0, 1500000.00, 'Share Capital'),
    ('3100', 0, 7108200.00, 'Retained Earnings'),
    ('3200', 0, 150000.00, 'Other Reserves'),
    ('9000', 95700.00, 0, 'Suspense Account'),
]

ob_df = pd.DataFrame(opening_balances, columns=['account_code', 'debit', 'credit', 'account_name'])
total_dr = ob_df['debit'].sum()
total_cr = ob_df['credit'].sum()
print(f"   → {len(ob_df)} entries")
print(f"   → Total Debits:  £{total_dr:,.2f}")
print(f"   → Total Credits: £{total_cr:,.2f}")
print(f"   → Balance: {'✓ BALANCED' if abs(total_dr - total_cr) < 0.01 else '✗ IMBALANCED by £' + f'{abs(total_dr - total_cr):,.2f}'}")
ob_df.to_csv(os.path.join(DATA_DIR, 'opening_balances.csv'), index=False)

# ============================================================
# 5. SALES ORDERS (October 2024)
# ============================================================
print("\n[5/13] Generating Sales Orders...")

sales_orders = []
so_num = 1001
products = {
    'Aerospace': [
        ('Turbine Blade Mount Assembly', 2800, 5500),
        ('Fuel System Bracket - Ti6Al4V', 1200, 2800),
        ('Landing Gear Pin - EN24T', 850, 1600),
        ('Engine Cowl Fastener Set', 350, 750),
        ('Hydraulic Manifold Block', 3200, 6500),
    ],
    'Automotive': [
        ('Drivetrain Housing - Cast Aluminium', 450, 950),
        ('Suspension Arm - Forged Steel', 280, 580),
        ('Brake Caliper Body', 180, 380),
        ('Crankshaft Bearing Cap', 120, 250),
        ('Exhaust Manifold Flange', 95, 195),
    ],
    'Industrial': [
        ('Hydraulic Cylinder Barrel', 1800, 3500),
        ('Precision Spindle Assembly', 4500, 8500),
        ('Gearbox Housing', 950, 1800),
        ('Linear Guide Block', 320, 680),
        ('Custom Jig Plate', 550, 1100),
    ]
}

for day in range(1, 32):
    if day in [5, 6, 12, 13, 19, 20, 26, 27]:  # skip weekends
        continue
    num_orders = random.randint(2, 5)
    for _ in range(num_orders):
        cust = random.choice(customers_data)
        segment = cust[2]
        prod_list = products[segment]
        prod = random.choice(prod_list)
        qty = random.randint(5, 150)
        unit_price = round(random.uniform(prod[1], prod[2]), 2)
        net_amount = round(qty * unit_price, 2)
        vat_amount = round(net_amount * 0.20, 2) if cust[3] == 'UK' else 0
        gross_amount = round(net_amount + vat_amount, 2)

        status = random.choices(
            ['Confirmed', 'Shipped', 'Invoiced', 'Cancelled'],
            weights=[15, 25, 55, 5]
        )[0]

        sales_orders.append({
            'order_id': f'SO-{so_num}',
            'order_date': f'2024-10-{day:02d}',
            'customer_id': cust[0],
            'customer_name': cust[1],
            'segment': segment,
            'product': prod[0],
            'quantity': qty,
            'unit_price': unit_price,
            'net_amount': net_amount,
            'vat_amount': vat_amount,
            'gross_amount': gross_amount,
            'currency': cust[4],
            'status': status,
            'payment_terms': cust[5],
        })
        so_num += 1

so_df = pd.DataFrame(sales_orders)
so_df.to_csv(os.path.join(DATA_DIR, 'sales_orders.csv'), index=False)
print(f"   → {len(so_df)} sales orders")
print(f"   → Total net value: £{so_df['net_amount'].sum():,.2f}")
print(f"   → By status: {dict(so_df['status'].value_counts())}")

# ============================================================
# 6. AR INVOICES
# ============================================================
print("\n[6/13] Generating AR Invoices...")

invoiced_orders = so_df[so_df['status'] == 'Invoiced'].copy()
ar_invoices = []
inv_num = 5001

for _, order in invoiced_orders.iterrows():
    inv_date = datetime.strptime(order['order_date'], '%Y-%m-%d') + timedelta(days=random.randint(1, 5))
    due_days = int(order['payment_terms'].replace('Net ', ''))
    due_date = inv_date + timedelta(days=due_days)

    status = random.choices(
        ['Paid', 'Open', 'Overdue', 'Partially Paid'],
        weights=[45, 30, 15, 10]
    )[0]

    if status == 'Overdue':
        due_date = inv_date + timedelta(days=random.randint(5, 20))

    amount_paid = 0
    if status == 'Paid':
        amount_paid = order['gross_amount']
    elif status == 'Partially Paid':
        amount_paid = round(order['gross_amount'] * random.uniform(0.3, 0.8), 2)

    ar_invoices.append({
        'invoice_id': f'INV-{inv_num}',
        'order_id': order['order_id'],
        'invoice_date': inv_date.strftime('%Y-%m-%d'),
        'due_date': due_date.strftime('%Y-%m-%d'),
        'customer_id': order['customer_id'],
        'customer_name': order['customer_name'],
        'net_amount': order['net_amount'],
        'vat_amount': order['vat_amount'],
        'gross_amount': order['gross_amount'],
        'amount_paid': amount_paid,
        'balance_due': round(order['gross_amount'] - amount_paid, 2),
        'currency': order['currency'],
        'status': status,
    })
    inv_num += 1

ar_df = pd.DataFrame(ar_invoices)
ar_df.to_csv(os.path.join(DATA_DIR, 'invoices_ar.csv'), index=False)
outstanding = ar_df[ar_df['status'] != 'Paid']['balance_due'].sum()
print(f"   → {len(ar_df)} AR invoices")
print(f"   → Outstanding balance: £{outstanding:,.2f}")
print(f"   → By status: {dict(ar_df['status'].value_counts())}")

# ============================================================
# 7. PAYMENTS RECEIVED (Cash Application)
# ============================================================
print("\n[7/13] Generating Payments Received (Cash Application)...")

paid_invoices = ar_df[ar_df['status'].isin(['Paid', 'Partially Paid'])].copy()
payments_received = []
pmt_num = 8001

match_statuses = ['Auto-Matched', 'Manual Match', 'Partial Payment',
                  'Overpayment', 'Underpayment', 'Unapplied - No Reference',
                  'Unapplied - Wrong Reference']

for _, inv in paid_invoices.iterrows():
    pay_date = datetime.strptime(inv['invoice_date'], '%Y-%m-%d') + timedelta(days=random.randint(5, 45))

    match_status = random.choices(
        match_statuses,
        weights=[40, 15, 10, 5, 5, 15, 10]
    )[0]

    if match_status == 'Overpayment':
        amount = round(inv['amount_paid'] * random.uniform(1.01, 1.15), 2)
    elif match_status in ['Unapplied - No Reference', 'Unapplied - Wrong Reference']:
        amount = round(inv['amount_paid'] * random.uniform(0.5, 1.5), 2)
    else:
        amount = inv['amount_paid']

    ref = inv['invoice_id']
    if match_status == 'Unapplied - No Reference':
        ref = ''
    elif match_status == 'Unapplied - Wrong Reference':
        ref = f'INV-{random.randint(1000, 4999)}'

    payments_received.append({
        'payment_id': f'PMT-{pmt_num}',
        'payment_date': pay_date.strftime('%Y-%m-%d'),
        'customer_id': inv['customer_id'],
        'customer_name': inv['customer_name'],
        'amount_received': amount,
        'currency': inv['currency'],
        'payment_method': random.choice(['BACS', 'BACS', 'BACS', 'CHAPS', 'Wire Transfer', 'Cheque']),
        'remittance_reference': ref,
        'invoice_id': inv['invoice_id'],
        'match_status': match_status,
        'allocated_amount': inv['amount_paid'] if match_status not in ['Unapplied - No Reference', 'Unapplied - Wrong Reference'] else 0,
        'unapplied_amount': round(amount - (inv['amount_paid'] if match_status not in ['Unapplied - No Reference', 'Unapplied - Wrong Reference'] else 0), 2),
    })
    pmt_num += 1

pmt_df = pd.DataFrame(payments_received)
pmt_df.to_csv(os.path.join(DATA_DIR, 'payments_received.csv'), index=False)
unapplied_total = pmt_df['unapplied_amount'].sum()
unapplied_pct = (pmt_df[pmt_df['match_status'].str.contains('Unapplied')].shape[0] / len(pmt_df)) * 100
print(f"   → {len(pmt_df)} payments received")
print(f"   → Unapplied cash: £{unapplied_total:,.2f} ({unapplied_pct:.1f}% of payments)")
print(f"   → Match status breakdown: {dict(pmt_df['match_status'].value_counts())}")

# ============================================================
# 8. PURCHASE ORDERS
# ============================================================
print("\n[8/13] Generating Purchase Orders...")

purchase_orders = []
po_num = 3001

po_items = {
    'Raw Materials - Steel': [('Mild Steel Bar EN3B 50mm', 45, 85), ('Stainless 316L Sheet 3mm', 120, 250), ('Tool Steel D2 Round', 180, 350)],
    'Raw Materials - Aluminium': [('Aluminium 6082-T6 Plate', 65, 140), ('Aluminium 7075 Bar', 95, 200)],
    'Raw Materials - Specialty Alloys': [('Titanium Ti6Al4V Bar', 450, 950), ('Inconel 718 Round', 680, 1200)],
    'Tooling & Consumables': [('Carbide End Mill 10mm', 35, 75), ('Indexable Insert Pack', 85, 165), ('Drill Bit Set HSS', 25, 55)],
    'Quality & Inspection Equipment': [('Digital Micrometer', 180, 350), ('CMM Probe Tip Kit', 220, 450)],
    'CNC Controls & Encoders': [('Linear Encoder 500mm', 850, 1800), ('Rotary Encoder Kit', 420, 950)],
    'Lubricants & Coolants': [('Cutting Fluid 200L Drum', 280, 480), ('Slideway Oil 20L', 45, 85)],
    'Industrial Gases': [('Argon Cylinder Refill', 65, 120), ('Nitrogen Bulk Delivery', 350, 680)],
    'MRO & Electrical': [('Electrical Contactor', 45, 95), ('Bearing Set 6205', 15, 35)],
    'MRO & Safety': [('Safety Glasses Case 12', 35, 65), ('Nitrile Gloves Box 100', 8, 18)],
    'Logistics & Freight': [('UK Next Day Delivery', 45, 150), ('International Pallet', 180, 450)],
    'International Freight': [('EU Road Freight', 350, 850), ('Air Freight - Express', 850, 2200)],
    'Audit & Advisory': [('Quarterly Audit Service', 8500, 15000)],
    'Tax Advisory': [('Tax Compliance Review', 5500, 12000)],
    'Insurance Services': [('Annual Premium Instalment', 12000, 25000)],
    'CAD/CAM Software': [('NX Annual Licence', 4500, 8500)],
    'ERP Licensing & Support': [('SAP S/4HANA Support Q3', 15000, 28000)],
    'Calibration Services': [('CMM Calibration Service', 1200, 2800)],
    'Energy Supply': [('Monthly Energy Supply', 18000, 32000)],
    'Water Supply': [('Monthly Water Supply', 2500, 4500)],
    'Waste Management': [('Monthly Waste Collection', 3500, 6500)],
    'Subcontract Machining': [('5-Axis Machining Batch', 2500, 8500), ('Turning Subcontract', 1500, 4500)],
    'Surface Treatment': [('Anodising Batch', 850, 2200), ('Chrome Plating Batch', 1200, 3500)],
    'Tooling Manufacture': [('Press Tool Set', 4500, 12000), ('Jig & Fixture', 2500, 6500)],
    'Packaging Materials': [('Corrugated Boxes Pallet', 350, 650), ('VCI Paper Roll', 180, 380)],
}

for day in range(1, 32):
    if day in [5, 6, 12, 13, 19, 20, 26, 27]:
        continue
    num_pos = random.randint(2, 4)
    for _ in range(num_pos):
        supplier = random.choice(suppliers_data)
        category = supplier[2]
        if category in po_items:
            item_list = po_items[category]
        else:
            item_list = [('General Supply Item', 100, 500)]
        item = random.choice(item_list)
        qty = random.randint(1, 50)
        unit_price = round(random.uniform(item[1], item[2]), 2)
        net_amount = round(qty * unit_price, 2)
        vat_amount = round(net_amount * 0.20, 2) if supplier[3] == 'UK' else 0
        gross_amount = round(net_amount + vat_amount, 2)

        status = random.choices(
            ['Approved', 'Goods Received', 'Invoiced', 'Closed', 'Cancelled'],
            weights=[10, 20, 35, 30, 5]
        )[0]

        purchase_orders.append({
            'po_id': f'PO-{po_num}',
            'po_date': f'2024-10-{day:02d}',
            'supplier_id': supplier[0],
            'supplier_name': supplier[1],
            'category': category,
            'item_description': item[0],
            'quantity_ordered': qty,
            'unit_price': unit_price,
            'net_amount': net_amount,
            'vat_amount': vat_amount,
            'gross_amount': gross_amount,
            'currency': supplier[4],
            'status': status,
            'payment_terms': supplier[5],
            'discount_terms': supplier[6],
            'approved_by': random.choice(['James Whitfield', 'David Okonkwo', 'Sarah Chen']),
        })
        po_num += 1

po_df = pd.DataFrame(purchase_orders)
po_df.to_csv(os.path.join(DATA_DIR, 'purchase_orders.csv'), index=False)
print(f"   → {len(po_df)} purchase orders")
print(f"   → Total net value: £{po_df['net_amount'].sum():,.2f}")

# ============================================================
# 9. GOODS RECEIPTS
# ============================================================
print("\n[9/13] Generating Goods Receipts...")

received_pos = po_df[po_df['status'].isin(['Goods Received', 'Invoiced', 'Closed'])].copy()
goods_receipts = []
gr_num = 6001

for _, po in received_pos.iterrows():
    po_date = datetime.strptime(po['po_date'], '%Y-%m-%d')
    gr_date = po_date + timedelta(days=random.randint(3, 15))

    # ~15% have quantity variance
    if random.random() < 0.15:
        qty_received = po['quantity_ordered'] + random.choice([-2, -1, 1, 2, -3])
        qty_received = max(1, qty_received)
        qty_variance = qty_received - po['quantity_ordered']
    else:
        qty_received = po['quantity_ordered']
        qty_variance = 0

    goods_receipts.append({
        'gr_id': f'GR-{gr_num}',
        'gr_date': gr_date.strftime('%Y-%m-%d'),
        'po_id': po['po_id'],
        'supplier_id': po['supplier_id'],
        'supplier_name': po['supplier_name'],
        'item_description': po['item_description'],
        'quantity_ordered': po['quantity_ordered'],
        'quantity_received': qty_received,
        'quantity_variance': qty_variance,
        'unit_price': po['unit_price'],
        'inspection_status': random.choices(['Passed', 'Failed', 'Pending'], weights=[80, 5, 15])[0],
        'received_by': random.choice(['Warehouse Team', 'Quality Control', 'Production Floor']),
    })
    gr_num += 1

gr_df = pd.DataFrame(goods_receipts)
gr_df.to_csv(os.path.join(DATA_DIR, 'goods_receipts.csv'), index=False)
variances = gr_df[gr_df['quantity_variance'] != 0]
print(f"   → {len(gr_df)} goods receipts")
print(f"   → {len(variances)} with quantity variances ({len(variances)/len(gr_df)*100:.1f}%)")

# ============================================================
# 10. AP INVOICES (with 2 duplicates)
# ============================================================
print("\n[10/13] Generating AP Invoices...")

invoiced_pos = po_df[po_df['status'].isin(['Invoiced', 'Closed'])].copy()
ap_invoices = []
ap_num = 7001

for _, po in invoiced_pos.iterrows():
    po_date = datetime.strptime(po['po_date'], '%Y-%m-%d')
    inv_date = po_date + timedelta(days=random.randint(5, 20))
    due_days = int(po['payment_terms'].replace('Net ', ''))
    due_date = inv_date + timedelta(days=due_days)

    # ~5% price variance
    if random.random() < 0.05:
        variance = round(po['net_amount'] * random.uniform(-0.05, 0.08), 2)
        inv_amount = round(po['net_amount'] + variance, 2)
    else:
        inv_amount = po['net_amount']
        variance = 0

    status = random.choices(['Pending Approval', 'Approved', 'Paid', 'On Hold'], weights=[15, 25, 50, 10])[0]

    ap_invoices.append({
        'ap_invoice_id': f'AP-{ap_num}',
        'invoice_date': inv_date.strftime('%Y-%m-%d'),
        'due_date': due_date.strftime('%Y-%m-%d'),
        'po_id': po['po_id'],
        'supplier_id': po['supplier_id'],
        'supplier_name': po['supplier_name'],
        'invoice_amount': inv_amount,
        'po_amount': po['net_amount'],
        'price_variance': variance,
        'vat_amount': round(inv_amount * 0.20, 2) if po['currency'] == 'GBP' else 0,
        'gross_amount': round(inv_amount * 1.20, 2) if po['currency'] == 'GBP' else inv_amount,
        'currency': po['currency'],
        'status': status,
        'three_way_match': 'Pass' if abs(variance) < 0.01 else 'Exception',
        'discount_terms': po['discount_terms'],
    })
    ap_num += 1

# Insert 2 deliberate duplicate invoices
if len(ap_invoices) >= 5:
    dup1 = ap_invoices[3].copy()
    dup1['ap_invoice_id'] = f'AP-{ap_num}'
    dup1['invoice_date'] = (datetime.strptime(dup1['invoice_date'], '%Y-%m-%d') + timedelta(days=2)).strftime('%Y-%m-%d')
    ap_invoices.append(dup1)
    ap_num += 1

    dup2 = ap_invoices[8].copy()
    dup2['ap_invoice_id'] = f'AP-{ap_num}'
    dup2['invoice_date'] = (datetime.strptime(dup2['invoice_date'], '%Y-%m-%d') + timedelta(days=1)).strftime('%Y-%m-%d')
    ap_invoices.append(dup2)
    ap_num += 1

ap_df = pd.DataFrame(ap_invoices)
ap_df.to_csv(os.path.join(DATA_DIR, 'invoices_ap.csv'), index=False)
exceptions = ap_df[ap_df['three_way_match'] == 'Exception']
print(f"   → {len(ap_df)} AP invoices (including 2 deliberate duplicates)")
print(f"   → 3-way match exceptions: {len(exceptions)} ({len(exceptions)/len(ap_df)*100:.1f}%)")

# ============================================================
# 11. PAYMENTS MADE (with early payment discounts)
# ============================================================
print("\n[11/13] Generating Payments Made...")

paid_ap = ap_df[ap_df['status'] == 'Paid'].copy()
payments_made = []
pm_num = 9001

for _, inv in paid_ap.iterrows():
    inv_date = datetime.strptime(inv['invoice_date'], '%Y-%m-%d')
    pay_date = inv_date + timedelta(days=random.randint(8, 35))

    discount_amount = 0.0
    discount_captured = False

    if inv['discount_terms'] != 'None' and '/' in str(inv['discount_terms']):
        parts = inv['discount_terms'].split('/')
        disc_pct = float(parts[0]) / 100
        disc_days = int(parts[1].split()[0])
        days_to_pay = (pay_date - inv_date).days

        if days_to_pay <= disc_days or random.random() < 0.40:
            discount_amount = round(inv['invoice_amount'] * disc_pct, 2)
            discount_captured = True

    amount_paid = round(inv['gross_amount'] - discount_amount, 2)

    payments_made.append({
        'payment_id': f'PYM-{pm_num}',
        'payment_date': pay_date.strftime('%Y-%m-%d'),
        'supplier_id': inv['supplier_id'],
        'supplier_name': inv['supplier_name'],
        'ap_invoice_id': inv['ap_invoice_id'],
        'invoice_amount': inv['gross_amount'],
        'discount_amount': discount_amount,
        'amount_paid': amount_paid,
        'currency': inv['currency'],
        'payment_method': random.choice(['BACS', 'BACS', 'BACS', 'CHAPS', 'Wire Transfer']),
        'discount_captured': discount_captured,
        'discount_terms': inv['discount_terms'],
    })
    pm_num += 1

pm_df = pd.DataFrame(payments_made)
pm_df.to_csv(os.path.join(DATA_DIR, 'payments_made.csv'), index=False)
discounts = pm_df[pm_df['discount_captured'] == True]
print(f"   → {len(pm_df)} payments made")
print(f"   → Discounts captured: {len(discounts)} payments, £{discounts['discount_amount'].sum():,.2f} saved")

# ============================================================
# 12. JOURNAL ENTRIES (Month-end accruals)
# ============================================================
print("\n[12/13] Generating Journal Entries...")

journal_entries = [
    ('JE-001', '2024-10-31', '6600', '1410', 42000.00, 'Depreciation - October 2024', 'Monthly'),
    ('JE-002', '2024-10-31', '6600', '1410', 8500.00, 'Depreciation - Intangibles Oct', 'Monthly'),
    ('JE-003', '2024-10-31', '6000', '2110', 285000.00, 'Payroll Accrual - October 2024', 'Monthly'),
    ('JE-004', '2024-10-31', '6100', '2110', 57000.00, 'Employee Benefits Accrual - Oct', 'Monthly'),
    ('JE-005', '2024-10-31', '6200', '2100', 28500.00, 'Rent Accrual - Bristol HQ Oct', 'Monthly'),
    ('JE-006', '2024-10-31', '6300', '2100', 18200.00, 'Utilities Accrual - October', 'Monthly'),
    ('JE-007', '2024-10-31', '6400', '1300', 12500.00, 'Insurance Prepaid Release - Oct', 'Monthly'),
    ('JE-008', '2024-10-31', '7200', '9000', 15800.00, 'FX Revaluation - EUR Receivables', 'Monthly'),
    ('JE-009', '2024-10-31', '7000', '2100', 9166.67, 'Interest Accrual - Long-term Debt Oct', 'Monthly'),
    ('JE-010', '2024-10-31', '7300', '2100', 2850.00, 'Bank Charges Accrual - October', 'Monthly'),
    ('JE-011', '2024-10-31', '5000', '1200', 38500.00, 'Raw Material Consumption - Oct', 'Monthly'),
    ('JE-012', '2024-10-31', '2400', '4100', 12000.00, 'Deferred Revenue Release - Oct', 'Monthly'),
    ('JE-013', '2024-10-31', '1120', '5000', 8500.00, 'Bad Debt Provision Increase - Oct', 'Quarterly'),
    ('JE-014', '2024-10-31', '2600', '5200', 5500.00, 'Warranty Provision Release - Oct', 'Monthly'),
    ('JE-015', '2024-10-31', '6700', '2100', 9691.33, 'IT & Office Supplies Accrual - Oct', 'Monthly'),
]

je_records = []
for je in journal_entries:
    je_records.append({
        'journal_id': je[0],
        'journal_date': je[1],
        'debit_account': je[2],
        'credit_account': je[3],
        'amount': je[4],
        'description': je[5],
        'frequency': je[6],
        'posted_by': random.choice(['Elena Vasquez', 'David Okonkwo']),
        'approved_by': 'Sarah Chen',
        'status': 'Posted',
    })

je_df = pd.DataFrame(je_records)
je_df.to_csv(os.path.join(DATA_DIR, 'journal_entries.csv'), index=False)
print(f"   → {len(je_df)} journal entries")
print(f"   → Total accruals: £{je_df['amount'].sum():,.2f}")

# ============================================================
# 13. SQLite DATABASE
# ============================================================
print("\n[13/13] Building SQLite Database...")

db_path = os.path.join(DB_DIR, 'meridian.db')
conn = sqlite3.connect(db_path)

# Load all DataFrames into tables
tables = {
    'chart_of_accounts': coa_df,
    'customers': cust_df,
    'suppliers': supp_df,
    'opening_balances': ob_df,
    'sales_orders': so_df,
    'invoices_ar': ar_df,
    'payments_received': pmt_df,
    'purchase_orders': po_df,
    'goods_receipts': gr_df,
    'invoices_ap': ap_df,
    'payments_made': pm_df,
    'journal_entries': je_df,
}

for table_name, df in tables.items():
    df.to_sql(table_name, conn, if_exists='replace', index=False)
    print(f"   → {table_name}: {len(df)} rows")

conn.close()
print(f"\n   Database saved: {db_path}")

# ============================================================
# SUMMARY
# ============================================================
print("\n" + "=" * 60)
print("DAY 1 DATA GENERATION COMPLETE")
print("=" * 60)
print(f"\nFiles generated in: {DATA_DIR}")
print(f"Database saved in:  {DB_DIR}")
print(f"\n{'File':<30} {'Rows':>6}")
print("-" * 38)
for name, df in tables.items():
    print(f"  {name + '.csv':<28} {len(df):>6}")
print(f"\n  {'meridian.db':<28} {'12 tables':>9}")
print(f"\nKey metrics:")
print(f"  Trial balance:          {'BALANCED' if abs(total_dr - total_cr) < 0.01 else 'IMBALANCED'}")
print(f"  Unapplied cash rate:    {unapplied_pct:.1f}%")
print(f"  3-way match exceptions: {len(exceptions)}")
print(f"  Duplicate AP invoices:  2")
print(f"  Discounts captured:     {len(discounts)} (£{discounts['discount_amount'].sum():,.2f})")
