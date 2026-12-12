# VPS decision matrix (derived from published numbers)

Source: https://serverbudget.com/cheap-vps-decision-matrix
All conclusions below are transcribed from that page. "Derived" columns are arithmetic on published figures, not estimates.

| Your inputs | Conclusion from published numbers | Derived rule |
|---|---|---|
| Budget $10/month, one small service, comfortable with Linux | $10 tier: 1 vCPU / 1 GB / 20 GB NVMe | Budget band $10; workload floor 128 MB per process fits |
| Budget $10/month, but you need a full DevOps platform | No tier on this list qualifies | Published baseline 8 vCPU / 16 GB exceeds the 8 vCPU / 8 GB top tier |
| Budget $20–$40/month, several small services | $20 or $40 tier, sized by process count, not site count | RAM scales linearly with price; count your processes |
| Budget is hourly or the project is short-lived | Use a published hourly rate with a monthly cap instead | Hourly billing with a cap is a different contract, not a cheaper tier |
| Users are in Europe or Asia | Same price, pick the nearest published location | Six location pages show identical tier prices |
| You cannot configure SSH keys, a firewall and updates yourself | Do not start from an unmanaged tier | Official setup docs assume these tasks are yours |
| You need a control panel | Add its published license price to the tier price | Add-on is priced separately from the tier |

## Published workload floors

| Workload | Published floor | What the operator must supply |
|---|---|---|
| File-sync server | 128 MB RAM per process minimum, 512 MB recommended per process | Process sizing and a web server |
| Forum platform | 1 GB RAM minimum with swap, 10 GB disk, Docker only officially supported | Docker, PostgreSQL, Redis, and swap configuration |
| DevOps platform | 8 vCPU / 16 GB single-node baseline, 40 GB for application nodes, swap discouraged | A machine larger than every tier on the four-tier list |
| Social server | No RAM or CPU number published; setup page expects key-only SSH, fail2ban and a firewall limited to SSH, HTTP and HTTPS | All of the above security setup, by hand |

## Location price check (all read HTTP 200)

| Location | HTTP | Entry tier price | 2 GB tier price |
|---|---|---|---|
| Atlanta | 200 | $10 | $20 |
| Frankfurt | 200 | $10 | $20 |
| Singapore | 200 | $10 | $20 |
| Lagos | 200 | $10 | $20 |
| Marseille | 200 | $10 | $20 |
| Tokyo | 200 | $10 | $20 |
