---
status: pending
tags: []
subject: Community medicine
topic: Occupational Health
up: 535
---

# List the social security measures for industrial workers

# Social Security Measures for Industrial Workers

**Social security** is primarily a social insurance program designed to provide comprehensive protection against socially recognized conditions, including poverty, old age, disability, sickness, and unemployment. It is an essential component of occupational health that ensures the physical, mental, and economic well-being of the workforce.

There are two primary approaches to any social security system:
1.  **<u>Social Assistance:</u>** Non-contributory benefits extended directly to vulnerable groups.
2.  **<u>Social Insurance:</u>** Contributory benefits extended to individuals as a matter of fundamental right.

> [!warning] Diagram Alert
> Flowchart depicting the two arms of the Social Security System (Social Assistance vs. Social Insurance) branching down into the specific Indian legislations for industrial workers

### Key Legislations in India

The social security measures for industrial workers in India are predominantly contained within five major legislations. 

**💡 Mnemonic to remember the 5 Acts:** 
***"<u>E</u>xtra <u>W</u>ealth <u>F</u>or <u>M</u>y <u>P</u>uppy"***
*   **E** = **E**mployees' State Insurance Act
*   **W** = **W**orkmen’s Compensation Act
*   **F** = **F**actories Act
*   **M** = **M**aternity Benefit Act
*   **P** = **P**ension Scheme

### Summary of Legislative Acts

| Name of the Act | Year Enacted | Core Social Security Provision |
| :--- | :--- | :--- |
| **Workmen’s Compensation Act** | 1923 | Provides financial compensation to workers or their dependents in cases of employment-related injuries or death. |
| **The Factories Act** | 1948 | Ensures health, safety, and welfare of workers at the workplace (e.g., limits working hours, mandates crèches, safety officers). |
| **Employees' State Insurance (ESI) Act** | 1948 | Comprehensive social insurance providing cash and medical benefits during sickness, maternity, and employment injury. |
| **Central Maternity Benefit Act** | 1961 | Protects the dignity of motherhood by providing paid maternity leave (currently up to 26 weeks for the first two children) and related benefits. |
| **The Family Pension Scheme** | 1971 | Provides long-term financial security and life pension to the industrial worker and their dependents after retirement or death. |

### Deep Dive: Employees' State Insurance (ESI) Act, 1948
The ESI Act is considered the most unique and comprehensive piece of social legislation in India, functioning as a self-financing health insurance scheme. It protects industrial workers against the fear of economic and physical ruin during emergencies. 

It provides seven distinct benefits to the insured employees and their dependents:

**💡 Mnemonic for the 7 ESI Benefits:** 
***"<u>M</u>y <u>S</u>ister <u>M</u>akes <u>D</u>elicious <u>D</u>onuts <u>F</u>or <u>R</u>abbits"***
1.  **<u>M</u>edical Benefit:** *Full medical care*, including primary, specialist, diagnostic, and inpatient care for the worker and dependents, free of cost.
2.  **<u>S</u>ickness Benefit:** Cash payments to compensate for wage loss during certified sickness (normally 70% of wages for up to 91 days in a year).
3.  **<u>M</u>aternity Benefit:** Paid leave for confinement, miscarriage, or pregnancy-related sickness (at 100% of average daily wages).
4.  **<u>D</u>isablement Benefit:** Cash payments for temporary or permanent (partial or total) disablement due to occupational injury or disease.
5.  **<u>D</u>ependent's Benefit:** Monthly pension (at 90% of wages) paid to dependents if the worker dies due to an employment injury.
6.  **<u>F</u>uneral Expenses:** A lump sum cash payment (up to Rs. 15,000) to meet the funeral expenses of a deceased insured person.
7.  **<u>R</u>ehabilitation Allowance:** Provision of artificial limbs, aids, and daily allowance for workers admitted to artificial limb centers.

### 🏥 Clinical & Public Health Relevance
*   **Prevention of "Social Drift":** When a breadwinner suffers an occupational disease (like Silicosis or Lead Poisoning) or an industrial accident, they face immediate loss of income. Effective social security acts as a tertiary preventive measure (rehabilitation) that prevents the family from *social drift*—the phenomenon of sliding down the socio-economic ladder due to disease-induced poverty.
*   **Sickness Absenteeism:** Without social security, sick workers might force themselves to work, spreading infections or worsening their condition. Benefits like the *Extended Sickness Benefit* (up to 2 years for 34 chronic diseases like TB, Leprosy, and Malignancy) ensure the worker can undergo complete clinical recovery without starving their family.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
