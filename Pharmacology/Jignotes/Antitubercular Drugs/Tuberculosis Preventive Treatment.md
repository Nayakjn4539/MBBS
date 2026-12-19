---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1046
---

# Tuberculosis Preventive Treatment

### Tuberculosis Preventive Treatment (Chemoprophylaxis)

**Tuberculosis Preventive Treatment** (TPT), also known as **[[Influenza#Chemoprophylaxis|chemoprophylaxis]]**, refers to the use of **antimicrobial agents** to prevent the progression of a **latent tuberculosis infection** (LTBI) into active clinical **[[tuberculosis]]**, or to suppress the infection in susceptible individuals recently exposed to **[[Mycobacterium tuberculosis]]**. Unlike the treatment of active disease which mandates multidrug regimens, preventive therapy is primarily directed at a smaller population of dormant or slowly dividing bacilli and can be managed with fewer drugs. 

#### Indications for Preventive Therapy
TPT is not prescribed indiscriminately; it is strictly targeted at high-risk populations where the benefits of preventing active disease outweigh the risks of drug-induced toxicity.

*   **Paediatric Patients**: Children who are susceptible contacts of patients with open (active) **[[Tuberculosis#Pulmonary Tuberculosis|pulmonary tuberculosis]]**.
*   **HIV-positive individuals**: Due to impaired cell-mediated immunity, [[HIV  AIDS|HIV]] co-infection drastically increases the risk of latent TB reactivation.
*   **Immunocompromised Patients**: Patients receiving heavy immunosuppressive therapy, particularly those starting on **anti-TNF-alpha agents** (such as **[[infliximab]]** or **[[adalimumab]]**). These patients must be screened with a **purified protein derivative** (PPD) test or similar assay before biologic therapy. If positive, they must receive prophylactic treatment to prevent fatal reactivation or dissemination of the disease.
*   **Close Contacts**: Close household or medical contacts of a patient with a confirmed open/active TB case.

> **Mnemonic to remember TPT Indications:** **CHIP**
> *   **C**ontacts (close contacts of active cases)
> *   **H**IV-positive patients
> *   **I**mmunosuppressed (e.g., patients on **infliximab**)
> *   **P**aediatric contacts

> [!warning] Diagram Alert
> flowchart showing the screening and initiation of tuberculosis preventive treatment in high risk populations like hiv and immunosuppressed patients

#### Standard Pharmacological Regimens
Selecting the correct drug regimen is based on patient compliance, underlying health, and local resistance patterns.

| Regimen Type | Drugs Used | Duration | Key Clinical Notes |
| :--- | :--- | :--- | :--- |
| **Classic Monotherapy** | **[[Isoniazid]]** (INH) | 6 months | The traditional gold standard. Highly effective but requires long-term patient compliance. |
| **Rifamycin-based Monotherapy** | **[[Rifampin]]** or **[[Rifapentine]]** | Varies (often 3-4 months) | Useful alternatives for **latent tuberculosis infection**, especially if the patient cannot tolerate INH. |
| **Combination Therapy** | **Isoniazid** + **Rifapentine** | 3 months (Once weekly) | High compliance rate due to the convenient once-weekly dosing schedule. |

#### Key Pharmacological Considerations
When prescribing **Tuberculosis Preventive Treatment**, the clinician must monitor for classical antitubercular drug adverse effects and adhere to strict prescribing principles:

1.  **Rule Out Active Disease:** Before initiating **chemoprophylaxis**, it is an absolute mandate to clinically and radiographically rule out active **tuberculosis**. Administering monotherapy (like INH alone) to a patient with active disease will rapidly lead to the selection of drug-resistant strains (e.g., **isoniazid-resistant tuberculosis**).
2.  **Hepatotoxicity:** Both **Isoniazid** and **Rifampin** can cause significant liver damage. Routine monitoring of liver enzymes is recommended, particularly in the elderly, chronic alcoholics, and those with pre-existing hepatic impairment.
3.  **Peripheral Neuritis:** A notorious dose-related side effect of **Isoniazid**. INH is structurally similar to **[[Vitamin B6|pyridoxine]]** (Vitamin B6); it competitively interferes with its utilization and promotes its excretion.
    *   *Clinical Pearl:* Always co-administer **pyridoxine** with INH therapy to prevent this neurological complication, particularly in high-risk groups such as diabetics, alcoholics, pregnant women, and **HIV-positive individuals**.
4.  **Enzyme Induction:** **Rifampin** and **Rifapentine** are potent inducers of the **cytochrome P450 system** (especially CYP3A4). They can accelerate the metabolism of numerous co-administered drugs, including **[[oral contraceptives]]**, **[[protease inhibitors]]**, and **[[Warfarin Sodium|warfarin]]**, leading to therapeutic failure of these medications.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
