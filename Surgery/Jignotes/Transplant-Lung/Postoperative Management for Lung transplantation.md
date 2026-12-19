---
status: pending
tags: []
subject: Surgery
topic: Transplant-Lung
up: 474
---
### Postoperative Management for Lung Transplantation

The management of a [[lung transplantation]] recipient is complex, balancing the suppression of the immune system to prevent rejection with the maintenance of sufficient immunity to prevent infection, while simultaneously managing the sequelae of major thoracic surgery.

#### 1. Immediate Intraoperative and Postoperative Phase

**Induction and Reperfusion**
*   **Steroid Administration:** Prior to reperfusion of the donor lung, 500 mg of intravenous methylprednisolone is typically administered to dampen the immediate inflammatory response.
*   **Anastomotic Considerations:** During implantation, the donor bronchus is cut short (one or two rings from the bifurcation) to minimize ischemia at the anastomosis site, as the bronchial circulation is interrupted during harvesting.

**Critical Care Monitoring**
*   **Ventilation:** Patients are maintained on mechanical ventilation initially. Extubation is planned once hemodynamics and gas exchange are stable.
*   **Fluid Balance:** Strict fluid management is essential to prevent [[Hemodynamic Pulmonary Edema|pulmonary edema]] in the reperfused graft (reimplantation response).
*   **Hemodynamics:** Close monitoring for right heart failure or [[pulmonary hypertension]] issues, as the right ventricle adapts to the new pulmonary vascular resistance.

---

#### 2. Immunosuppressive Therapy

The goal is to prevent [[immunosuppression and rejection following Heart transplantation#Allograft Rejection|allograft rejection]]. Regimens are generally similar to other solid organ transplants but often require higher levels of immunosuppression due to the lung's high immunogenicity.

**Standard Triple Therapy Regimen:**
1.  **Calceneurin Inhibitor:** [[Tacrolimus]] is the most commonly used agent.
2.  **Antiproliferative Agent:** [[Mycophenolate mofetil]] (or mycophenolic acid).
3.  **Corticosteroids:** [[Prednisolone]] is used for maintenance, tapered down over time.

**Induction Therapy:**
*   **IL-2 Receptor Antagonists:** [[Basiliximab]] may be used for induction to reduce early rejection risk.
*   **Anti-CD52 Antibodies:** Alemtuzumab is an alternative for induction in high-risk patients.

---

#### 3. Post-Transplant Complications and Management

Management focuses on the early detection and treatment of surgical complications, rejection, and infection.

| Category | Specific Complication | Management/Notes |
| :--- | :--- | :--- |
| **Surgical** | **Bronchial Anastomotic Complications** | Ischemia can lead to dehiscence or stenosis. Minimizing donor bronchus length during surgery helps prevention. |
| | **Vascular Stenosis** | Rare; affects pulmonary artery or vein anastomoses. |
| **Rejection** | **Acute Rejection** | Diagnosed via surveillance transbronchial biopsy or clinical deterioration. |
| | **Chronic Rejection** | Manifests as Bronchiolitis Obliterans Syndrome (BOS). It is a major cause of late morbidity. |
| **Malignancy** | **PTLD** | Post-transplant lymphoproliferative disease is associated with [[Epstein-Barr virus]] (EBV). Incidence is high in lung transplant recipients. |

> [!warning] Diagram Alert
> Timeline of post-transplant infections showing Early (<1 month), Middle (1-6 months), and Late (>6 months) risks

#### 4. Infection Prophylaxis and Management

The lung is in direct contact with the external environment, making it highly susceptible to infections.

**Bacterial Infections**
*   **Early Phase (<1 month):** Healthcare-associated pathogens (e.g., *Pseudomonas aeruginosa*, MRSA) are common causes of [[pneumonia]] and surgical site infections.
*   **Late Phase (>6 months):** Encapsulated bacteria like *Streptococcus pneumoniae* and *Haemophilus influenzae* become more common.

**Viral Infections**
*   **Cytomegalovirus (CMV):**
    *   A major viral pathogen affecting transplant recipients, typically occurring 1–4 months post-transplant.
    *   **Prophylaxis:** Antiviral prophylaxis (e.g., [[valganciclovir]]) is standard.
*   **Human Herpesvirus 6 (HHV-6):** Can cause pneumonitis or encephalitis.

**Fungal Infections**
*   **Aspergillus:**
    *   The lung is a common site for *Aspergillus* infection.
    *   **Prophylaxis:** Antifungal agents are often used early post-transplant.
    *   **Treatment:** [[Voriconazole]] or [[Posaconazole]] are used for treatment, though drug interactions with calcineurin inhibitors must be monitored.
*   **Pneumocystis jirovecii:**
    *   Prophylaxis with Trimethoprim-sulfamethoxazole (TMP-SMX) is mandatory to prevent Pneumocystis pneumonia (PCP).

**Mycobacterial Infections**
*   Patients are at risk for both *Mycobacterium tuberculosis* and non-tuberculous mycobacteria. Surveillance is required.

---

#### 5. Long-term Follow-up

*   **Surveillance Biopsies:** Routine transbronchial biopsy is performed to detect rejection (acute cellular rejection) before symptoms arise.
*   **Spirometry:** Regular monitoring of FEV1 is critical. A sustained drop in FEV1 is the primary indicator of Bronchiolitis Obliterans Syndrome.
*   **Vaccination:** Patients should receive pneumococcal and influenza vaccines but must avoid live-attenuated vaccines (e.g., MMR, Varicella).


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
