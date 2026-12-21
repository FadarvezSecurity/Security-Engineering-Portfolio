# Standards crosswalk

How each document in this program maps to public frameworks. Control IDs reference each framework; descriptions are in my own words, and framework text is not reproduced. Procedures inherit the mapping of the standard they implement.

## Program

| Document | NIST SP 800-53 Rev. 5 | ISO/IEC 27001:2022 | NIST CSF 2.0 | Other |
| --- | --- | --- | --- | --- |
| POL-01 Security program policy | PM-1, PE-1, MP-1, SR-1, IR-1 | Clause 5.2; Annex A 5.1 | GV.PO, GV.RR | ASIS ESRM |
| RSK-01 Risk assessment method | RA-3, PM-9 | Clauses 6.1.2, 8.2 | GV.RM, ID.RA | NIST SP 800-30 Rev. 1, ISO 31000, Open FAIR |
| RSK-02 Exceptions and risk acceptance | CA-5, PM-4 | Clause 6.1.3 | GV.RM | NIST SP 800-37 Rev. 2 |

## Physical security

| Document | NIST SP 800-53 Rev. 5 | ISO/IEC 27001:2022 Annex A | NIST CSF 2.0 | Other |
| --- | --- | --- | --- | --- |
| PHY-STD-01 Layered zones | PE-3, PE-18 | 7.1, 7.2, 7.3 | PR.AA-06 | ANSI/TIA-942, EN 50600 |
| PHY-STD-02 Access control | PE-2, PE-3 | 7.2, 5.15 | PR.AA-06 | |
| PHY-STD-03 Access lifecycle | PE-2, PS-4, PS-5, PS-7 | 5.18, 6.5 | PR.AA-05, PR.AA-06 | |
| PHY-STD-04 Visitors and escorts | PE-3, PE-8 | 7.2 | PR.AA-06 | |
| PHY-STD-05 Keys and locks | PE-3 | 7.2, 7.3 | PR.AA-06 | |
| PHY-STD-06 Alarm and video monitoring | PE-6, AU-11 | 7.4 | DE.CM-02 | |
| PHY-STD-07 Third-party operated facilities | PE family, SA-9 | 5.19 to 5.22 | GV.SC | SOC 2 |

## Logistics and supply chain

| Document | NIST SP 800-53 Rev. 5 | ISO/IEC 27001:2022 Annex A | NIST CSF 2.0 | Other |
| --- | --- | --- | --- | --- |
| LOG-STD-01 Secure transport | MP-5, PE-16, SR-3 | 7.9, 7.10, 5.14 | PR.DS-01 | TAPA TSR, ISO 28000 |
| LOG-STD-02 Tamper-evident seals | MP-5, SR-9 | 7.10 | PR.DS-01 | TAPA TSR, C-TPAT |
| LOG-STD-03 Carrier and vendor assurance | SR-6, SA-9 | 5.19 to 5.22 | GV.SC | TAPA FSR and TSR, C-TPAT |
| LOG-STD-04 Hardware integrity on receipt | SR-10, SR-11, PE-16 | 5.21 | GV.SC, ID.AM | NIST SP 800-161 Rev. 1, NIST SP 800-193 |

## Data-bearing devices

| Document | NIST SP 800-53 Rev. 5 | ISO/IEC 27001:2022 Annex A | NIST CSF 2.0 | Other |
| --- | --- | --- | --- | --- |
| DBD-STD-01 Device classification | RA-2, CM-8 | 5.9, 5.12, 5.13 | ID.AM | NIST SP 800-88 Rev. 2 |
| DBD-STD-02 Volatility disclosure | SR-4, CM-8 | 5.20, 5.21 | ID.AM, GV.SC | |
| DBD-STD-03 Secure storage | MP-4, PE-3 | 7.10 | PR.DS-01 | |
| DBD-STD-04 Chain of custody | MP-5, PE-16, PE-20 | 7.10, 5.9 | ID.AM-08 | |
| DBD-STD-05 Repair and return | MA-2, MP-6, SR-12 | 7.13, 7.14 | PR.DS-01 | |
| DBD-STD-06 Media sanitization | MP-6 | 7.14, 8.10 | PR.DS-01 | NIST SP 800-88 Rev. 2, IEEE 2883 |
| DBD-STD-07 Sanitization verification | MP-6(1), MP-6(2) | 7.14, 8.10 | PR.DS-01 | NIST SP 800-88 Rev. 2 |
| DBD-STD-08 Disposal and third parties | MP-6, SR-12, SA-9 | 7.14, 5.19 to 5.22 | GV.SC | NSA/CSS EPL, NAID AAA, R2v3 |

## Incident response

| Document | NIST SP 800-53 Rev. 5 | ISO/IEC 27001:2022 Annex A | NIST CSF 2.0 | Other |
| --- | --- | --- | --- | --- |
| IR-POL-01 Incident response policy | IR-1, IR-8 | 5.24 | RS.MA | NIST SP 800-61 Rev. 3 |
| IR-STD-01 Severity matrix | IR-4, IR-5 | 5.25 | RS.AN | ISO/IEC 27035 |
| IR-STD-02 Escalation and communications | IR-6, IR-7 | 5.26, 6.8 | RS.CO | |
| IR-STD-03 Evidence handling | IR-4, AU-9 | 5.28 | RS.AN | |
| IR-PRC-02 Post-incident review | IR-4 | 5.27 | ID.IM | |
