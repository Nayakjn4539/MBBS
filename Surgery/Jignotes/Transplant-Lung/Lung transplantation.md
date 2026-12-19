---
status: pending
tags: []
subject: Surgery
topic: Transplant-Lung
up: 472
---

# Lung Transplantation

Lung transplantation is a complex but life-saving therapeutic option for patients with end-stage pulmonary disease who have exhausted medical management. It involves replacing one or both diseased lungs with healthy donor organs.

### Indications
The decision to transplant depends on the underlying pathology and the potential for survival benefit. Common indications include:

*   **Chronic Obstructive Pulmonary Disease (COPD) / [[Emphysema]]:** The most common indication for single lung transplant, though double lung is increasingly preferred.
*   **Interstitial Lung Disease (ILD):** Such as [[idiopathic pulmonary fibrosis]].
*   **[[Cystic Fibrosis]] (CF):** Usually requires **bilateral** lung transplantation to prevent cross-contamination of the new lung from the remaining septic native lung.
*   **[[Pulmonary Hypertension]]:** Can be treated with double lung transplant or heart-lung transplantation if there is associated [[congenital heart disease]] or severe right ventricular failure.

### Donor Selection Criteria
Strict criteria are applied to ensure the viability of the graft, as the lungs are susceptible to damage (neurogenic pulmonary edema, aspiration, trauma) during the dying process.

**Standard Criteria for Lung Donors:**

| Parameter | Criterion |
| :--- | :--- |
| **Age** | < 55 years |
| **Smoking History** | < 20 pack-years |
| **Chest Radiograph** | Clear fields (No consolidation/edema) |
| **Oxygenation** | Arterial O2 tension ($PaO_2$) > 300 mmHg (on 100% $FiO_2$ / PEEP 5) |
| **Sputum** | Negative Gram stain of bronchial secretions |
| **History** | No significant chest trauma, aspiration, or purulent pneumonia |

### Organ Preservation
*   **Cold Ischemia Time:** The lung has a relatively short safe preservation time compared to the kidney. The safe maximum cold ischemia time is **3–8 hours**.
*   **Preservation Solution:** Organs are flushed with preservation fluid (e.g., Perfadex) and stored at 4°C to minimize metabolic demand.
*   **Ex Vivo Lung Perfusion (EVLP):** A newer technique where lungs are perfused and ventilated outside the body to assess function and potentially rehabilitate marginal donor lungs before implantation.

### Surgical Technique

The procedure can be performed via thoracotomy (usually posterolateral) or a "clamshell" incision (transverse sternothoracotomy) for bilateral sequential transplants.

#### 1. Recipient Preparation
*   The recipient lung bronchial secretions are sent for microbiology.
*   The pulmonary hilum is prepared by circumferentially opening the pericardium to mobilize the left atrium and pulmonary artery.
*   **Bronchial Arteries:** These are ligated to prevent significant bleeding.
*   **Crucial Step:** Denudation (stripping blood supply) of the recipient bronchus should be avoided to limit local ischemia at the site of the anastomosis.

#### 2. Sequence of Anastomosis
The implantation follows a specific order to ensure hemodynamic stability and proper de-airing.

> [!warning] Diagram Alert
> anatomical diagram showing the lung hilum and the order of anastomosis: PV first, then Bronchus, then PA

**Order of Anastomosis:**
1.  **Pulmonary Vein:** Anastomosed first using a cuff of the donor left atrium to the recipient left atrium.
2.  **Bronchus:** Bronchial anastomosis is performed next.
3.  **Pulmonary Artery:** Anastomosed last.

> **Mnemonic for Anastomosis Sequence:**
> **VBA** (Very Bad Air) -> **V**ein, **B**ronchus, **A**rtery.

#### 3. Heart-Lung Transplantation
This is reserved for patients with Eisenmenger's syndrome or end-stage lung disease with irreparable cardiac defects.
*   **Sequence:** The heart and lungs are implanted en bloc.
*   **Anastomoses:** Trachea $\rightarrow$ Right Atrium $\rightarrow$ Aorta.

### Postoperative Management and Complications

#### Immunosuppression
Standard triple-drug therapy is typically utilized:
1.  **Calcineurin Inhibitor:** [[Tacrolimus]] or [[Cyclosporine]].
2.  **Antiproliferative Agent:** [[Mycophenolate mofetil]] or [[Azathioprine]].
3.  **Corticosteroids:** [[Prednisolone]].

#### Complications
**1. Surgical Complications:**
*   **Anastomotic Dehiscence/Ischemia:** The bronchial anastomosis is the "Achilles' heel" of lung transplants because the bronchial arterial circulation is usually not re-anastomosed immediately (reliance on retrograde flow).
*   **Phrenic Nerve Injury:** Leading to diaphragmatic paralysis.

**2. Primary Graft Dysfunction (PGD):**
*   A form of acute lung injury occurring within the first 72 hours due to ischemia-reperfusion injury.
*   Characterized by hypoxemia and pulmonary edema (non-cardiogenic).

**3. Rejection:**
*   **Acute Rejection:** Common in the first few months. Managed with pulsed steroids.
*   **Chronic Lung Allograft Dysfunction (CLAD):** The major limiter of long-term survival. Often manifests as **Bronchiolitis Obliterans Syndrome (BOS)**, causing progressive airway obstruction.

**4. Infection:**
*   **Bacterial:** Pneumonia (highest risk in the first month).
*   **Viral:** [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (CMV) is a major concern; requires prophylaxis.
*   **Fungal:** *Aspergillus* infections (anastomotic site or invasive).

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
