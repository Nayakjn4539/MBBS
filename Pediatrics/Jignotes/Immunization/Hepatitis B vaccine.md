---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 166
---

### Hepatitis B Vaccine

**Vaccine Type and Composition**
*   **Class:** Killed subunit vaccine or recombinant vaccine. 
*   **Preparation:** Synthesized using the recombinant DNA technique. 
*   **Antigen Content:** Contains 10 mcg (for children up to 19 years) or 20 mcg (for adults >19 years) of [[Viral Hepatitis B and C\|Hepatitis B surface antigen]] (HBsAg) per dose.

**Dosage, Route, and Administration**
*   **Dose:** *0.5 mL* for children and adolescents (<19 years); *1.0 mL* for adults (>18 years). 
*   **Route:** Deep intramuscular injection (IM). 
*   **Site:** Preferred site in infants and young children is the anterolateral aspect of thigh.

**Storage and Cold Chain**
*   **Temperature:** Must be stored strictly between **2–8°C**. 
*   **Sensitivity:** It is a freeze-sensitive vaccine and should never be frozen. It is also heat-stable but can lose potency if exposed to extreme heat or prolonged freezing.

---

### Immunization Schedule

> [!warning] Diagram Alert
> Flowchart depicting the Hepatitis B vaccination schedule for neonates based on maternal HBsAg status

**National Immunization Schedule (NIS) & IAP Guidelines**
*   **Birth Dose (Zero dose):** Administered within **24 hours of birth** to all institutional deliveries. This is critically important to protect the baby from vertical transmission (mother-to-child) of Hepatitis B infection during delivery.
*   **Primary Series:** Administered at **6, 10, and 14 weeks** of age.
    *   In the current national schedule, these doses are given as part of the [[pentavalent vaccine]] (DTwP + Hepatitis B + Hib).
    *   Alternatively, it can be given as a standalone vaccine at 0, 1, and 6 months.
*   *Note on combination vaccines:* If combination vaccines (like pentavalent vaccine or hexavalent vaccine) are used in the primary schedule, administration of a total of **4 doses of Hepatitis B** (Birth + 6, 10, 14 weeks) is justified and medically permissible.

---

### Special Indications & High-Risk Groups

While routine immunization is universal, specific high-risk groups must be prioritized for catch-up or targeted vaccination:
*   **Neonates of HBsAg-positive mothers:** High risk of perinatal transmission. They should receive the Hepatitis B vaccine along with Hepatitis B immune globulin (HBIG) immediately after birth.
*   **Patients with chronic illnesses:** Children with [[chronic liver disease]] or [[chronic renal failure]] (including those on hemodialysis).
*   **Hematological conditions:** Children with [[hemophilia]], [[thalassemia]], or those receiving regular blood transfusions and blood products.
*   **Contacts and Lifestyle:** Close family contacts of a confirmed case or carrier, parenteral drug abusers and their household contacts, and babies born to intravenous drug-misusing mothers. 
*   **Travelers:** Children traveling to areas of high endemic prevalence.

> **Mnemonic for High-Risk Groups needing Hepatitis B Vaccination:**
> **B.L.O.O.D.**
> **B** - **B**leeding disorders (e.g., hemophilia) requiring transfusions
> **L** - **L**iver disease (chronic)
> **O** - **O**ffspring of HBsAg-positive mothers
> **O** - **O**ccupational or household contacts of carriers
> **D** - **D**ialysis patients (chronic renal failure)

---

### Efficacy and Safety

| Feature | Details |
| :--- | :--- |
| **Efficacy** | Highly immunogenic; provides **>94-95% protection** after completion of the primary series. |
| **Herd Immunity** | High levels of antibodies induced by the vaccine prevent transmission, providing excellent herd effect. |
| **Side Effects** | Very safe. Major side effects are essentially **none**. Minor local reactions (pain at the injection site) or mild fever may occur. |
| **Contraindications** | Serious [[hypersensitivity]] or [[anaphylaxis]] to a previous dose or vaccine components. |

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
