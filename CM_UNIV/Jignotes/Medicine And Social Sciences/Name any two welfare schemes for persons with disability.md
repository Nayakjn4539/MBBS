---
status: pending
tags: []
subject: Community medicine
topic: Medicine And Social Sciences
up: 424
---

# Name any two welfare schemes for persons with disability

### **Welfare Schemes for Persons with Disability**

The Government of India and the Ministry of Social Welfare operate various schemes to ensure the medical, educational, vocational, and social rehabilitation of persons with disabilities. 

Here are the major welfare schemes implemented to support this vulnerable group:

| Scheme Name | Key Provisions and Beneficiaries |
| :--- | :--- |
| **1. Assistance for Aids and Appliances** | Provides essential physical aids and appliances (e.g., crutches, wheelchairs, spectacles, and hearing aids) to improve independent mobility and functioning. <br>• **Free of cost:** If the beneficiary's monthly income is up to ₹1,200. <br>• **50% subsidized cost:** If the monthly income is between ₹1,201 to ₹2,500. |
| **2. Incentive Scheme for Employers to Employ Persons with Disabilities** | Designed to boost vocational rehabilitation by encouraging the private sector to hire disabled individuals. <br>• The Government bears the employer’s share of the **Provident Fund (PF) contribution** (for wages up to ₹25,000/month) for the first **3 years** of employment. |
| **3. Assistance to Voluntary Organizations for the Disabled** | Financial grants are given to NGOs to fund education, training, and rehabilitation centers (including halfway homes for those recovering from mental illnesses). <br>• **Up to 90% assistance** is provided in urban areas.<br>• **Up to 95% assistance** is provided in rural areas. |
| **4. Assistance for the Establishment of Special Schools** | Grants of up to 90% are given to NGOs and voluntary organizations to set up special education schools. <br>• *Preference* is given to opening schools in new districts and upgrading existing ones. |

***

### **Mnemonic to Remember the Schemes**

Just remember the vowels **<u>A E I O U</u>**:
*   **A** – **A**ssistance for **A**ids and Appliances
*   **E** – **E**mployer Incentive Scheme
*   **I** – **I**nstitutions (Establishment of Special Schools)
*   **O** – **O**rganizations (Financial Assistance to Voluntary NGOs)
*   **U** – **U**pliftment of Leprosy-cured persons (A specific grant scheme for early intervention and economic rehabilitation)

***

### **Clinical & Public Health Relevance**
*   **Tertiary Prevention:** Providing physical aids (like calipers, artificial limbs, or hearing aids) is a core component of *medical rehabilitation*. 
*   **Breaking the Chain:** An impairment (loss of anatomical structure/function) causes a disability (inability to perform normal activities). If not rehabilitated vocationally and socially, this disability turns into a **handicap** (social and economic disadvantage). 
*   **Preventing Social Drift:** Welfare and employment schemes ensure that individuals do not face *social drift*—the phenomenon of sliding down the socioeconomic ladder due to a loss of income-generating ability. By integrating them into the workforce, their personal dignity, confidence, and quality of life are restored. 

> [!warning] Diagram Alert
> A sequential flowchart showing the progression from Disease ➔ Impairment ➔ Disability ➔ Handicap, specifically highlighting where welfare schemes (Medical, Vocational, and Social Rehabilitation) intervene to halt the progression to a handicap.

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
