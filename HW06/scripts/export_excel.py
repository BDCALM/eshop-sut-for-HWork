#!/usr/bin/env python3
"""Export existing HW06 case tables and computed status totals to Excel."""
from collections import Counter
from pathlib import Path
import json, re
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
SOURCES = [('FR04', ROOT/'test-cases/api1-fr04-users-me.md'),
           ('FR08', ROOT/'test-cases/api2-fr08-checkout.md'),
           ('FR18', ROOT/'test-cases/api3-fr18-admin-order-status.md')]
OUTPUT = ROOT/'test-cases/HW06-test-cases.xlsx'
SUMMARY = ROOT/'reports/excel-summary.json'


def clean(value):
    value = value.strip().replace('`', '').replace('**', '')
    return "'"+value if value.startswith(('=', '+', '-', '@')) else value


def parse(path):
    lines=path.read_text(encoding='utf-8').splitlines(); header=None; output=[]
    for line in lines:
        if not line.startswith('|'): header=None; continue
        cells=[x.strip() for x in line.strip().strip('|').split('|')]
        if any(x in cells for x in ('TC_ID','Mã Test case')):
            header=cells; continue
        if not header or len(cells)!=len(header): continue
        match=re.fullmatch(r'\*\*(TC-FR\d+-EXT-\d+)\*\*|(TC-FR\d+(?:-EXT)?-\d+)',cells[0])
        if match:
            normalized_header = ['TC_ID', *header[1:]]
            cells[0] = match.group(1) or match.group(2)
            output.append(dict(zip(normalized_header,cells)))
    return output


def main():
    wb=Workbook(); summary=wb.active; summary.title='Summary'; counts={}
    for name,path in SOURCES:
        rows=parse(path)
        if not rows: raise ValueError(f'No test case rows found in {path}')
        ws=wb.create_sheet(name); columns=[]
        for row in rows:
            for key in row:
                if key not in columns: columns.append(key)
        ws.append(columns)
        for row in rows: ws.append([clean(row.get(key,'')) for key in columns])
        ws.freeze_panes='B2'; ws.auto_filter.ref=ws.dimensions
        audit=Counter(clean(row.get('Audit_Status','')) or 'UNRECORDED' for row in rows)
        execution=Counter(clean(row.get('Execution_Status','')) or 'UNRECORDED' for row in rows)
        counts[name]={'total':len(rows),'audit':dict(audit),'execution':dict(execution)}
    # FR-08 extensions are recorded in the working-process guide, not its case table.
    guide=ROOT/'working-process/2. test-instruction-FR08.md'
    ws=wb['FR08']; extra=[]
    for line in guide.read_text(encoding='utf-8').splitlines():
        m=re.match(r'^\| (EXT-0[1-5]) — ([^|]+) \| ([^|]+) \| ([^|]+) \|$',line)
        if m: extra.append(m.groups())
    if len(extra)!=5: raise ValueError('Expected five FR-08 extension entries in guide')
    cols=[c.value for c in ws[1]]
    for number,title,evidence,result in extra:
        row={'TC_ID':f'TC-FR08-{number}','Tiêu đề':title,'Thay đổi so với N / tiền điều kiện':evidence,
             'Kỳ vọng hoặc quan sát':result,'Audit_Status':'UNRECORDED','Execution_Status':'UNRECORDED'}
        ws.append([clean(row.get(key,'')) for key in cols])
    counts['FR08']['total']+=len(extra)
    for dim in ('audit','execution'): counts['FR08'][dim]['UNRECORDED']=counts['FR08'][dim].get('UNRECORDED',0)+len(extra)
    ws.auto_filter.ref=ws.dimensions
    summary.append(['API','Total cases','Audit status','Count','Execution status','Count'])
    for name,c in counts.items():
        audits=list(sorted(c['audit'].items())); executions=list(sorted(c['execution'].items()))
        for i in range(max(len(audits),len(executions))):
            a=audits[i] if i<len(audits) else ('',None); e=executions[i] if i<len(executions) else ('',None)
            summary.append([name if i==0 else '',c['total'] if i==0 else None,a[0],a[1],e[0],e[1]])
    summary.append([]); summary.append(['Note','Execution labels are copied from case tables; blank extended statuses are unrecorded. FR08 extensions are summarized from the working-process guide.'])
    for ws in wb:
        ws.freeze_panes=ws.freeze_panes or 'B2'
        for cell in ws[1]: cell.font=Font(bold=True,color='FFFFFF');cell.fill=PatternFill('solid',fgColor='1F4E78');cell.alignment=Alignment(wrap_text=True,vertical='top')
        for col in ws.columns:
            letter=get_column_letter(col[0].column); ws.column_dimensions[letter].width=min(65,max(16,max(len(str(c.value or '')) for c in col[:100])+2))
        for row in ws.iter_rows(min_row=2):
            for cell in row: cell.alignment=Alignment(wrap_text=True,vertical='top')
    wb.save(OUTPUT); SUMMARY.write_text(json.dumps(counts,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(counts,ensure_ascii=False))

if __name__=='__main__': main()
