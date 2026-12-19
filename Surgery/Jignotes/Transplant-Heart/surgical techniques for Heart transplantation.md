---
status: pending
tags: []
subject: Surgery
topic: Transplant-Heart
up: 468
---

### **Surgical Techniques for Heart Transplantation**

The gold standard surgical treatment for end-stage heart failure is Orthotopic Heart Transplantation. The procedure requires precise coordination between the donor retrieval team and the recipient implantation team to minimize ischemic time, which is a strong risk factor for mortality if it exceeds 3–4 hours.

The operation involves placing the patient on [[Cardiopulmonary Bypass]] (CPB), excising the diseased heart, and implanting the donor organ.

#### **I. Donor Heart Retrieval and Preservation**
Before implantation, the donor heart must be carefully procured and preserved.
*   **Arrest:** The donor heart is arrested using **cardioplegic solutions** infused into the aortic root. These solutions inhibit the Na+/K+ ATPase pump or cause cellular depolarization to induce rapid diastolic cardiac arrest.
*   **Cooling:** The organ is uniformly cooled and stored in cold preservation solution for transport.
*   **Technique:** The heart is excised and prepared.
    *   *Note:* With the advent of donation after circulatory death (DCD), retrieval techniques now also facilitate donor circulatory arrest heart donation.

---

#### **II. Recipient Operation: Preparation and Cardiectomy**

**1. Access and Cannulation**
*   **Incision:** A Median Sternotomy is performed to expose the mediastinum.
*   **Vessel Isolation:** The Aorta, Superior Vena Cava (SVC), and Inferior Vena Cava (IVC) are encircled.
*   **Heparinization:** Systemic heparin is administered to prevent clotting during bypass.
*   **Cannulation:**
    *   **Arterial:** The Ascending Aorta is cannulated to return oxygenated blood to the body.
    *   **Venous:** The SVC and IVC are cannulated individually to drain deoxygenated blood into the reservoir.

**2. Cardiopulmonary Bypass (CPB)**
*   Once cannulation is secure, CPB is established.
*   The patient is cooled to approximately **32°C**.
*   The aorta is cross-clamped to isolate the heart from the systemic circulation.

**3. Excision (Cardiectomy)**
*   The diseased heart is excised, leaving behind the posterior walls of the Left Atrium and Right Atrium (in the biatrial technique) or cuffs of the great vessels and the left atrial cuff (in the bicaval technique) to serve as anchors for the new heart.

---

#### **III. Implantation Sequence**

The anastomosis of the donor heart to the recipient is performed in a specific order to ensure structural stability and minimize air embolism.

**> [!warning] Diagram Alert
> Illustration showing the four main anastomoses of an orthotopic heart transplant in order**

**Sequence of Anastomosis:**
The standard sequence for suturing the donor heart is as follows:

1.  **Left Atrium:** This is usually the first and most difficult anastomosis due to its posterior location.
2.  **Right Atrium** (or SVC and IVC individually in bicaval technique).
3.  **Pulmonary Artery.**
4.  **Aorta.**

**Mnemonic for Sequence:** **L**ittle **R**ed **P**umping **A**pparatus
*   **L**eft Atrium
*   **R**ight Atrium
*   **P**ulmonary Artery
*   **A**orta

---

#### **IV. Intraoperative Adjuncts**

*   **Air Embolism Prevention:** Carbon Dioxide is insufflated into the pericardial cavity during the procedure. Since CO2 is more soluble than air, this displaces air and reduces the risk of air embolism during reperfusion.
*   **Reperfusion:** After the anastomoses are complete, the aortic cross-clamp is removed, and the heart is allowed to fill with blood and rewarm.
*   **Pacing:** Epicardial pacing wires are often placed as the denervated heart may initially have bradycardia or conduction abnormalities.

---

#### **V. Post-Transplant Monitoring**

*   **Rejection Monitoring:** The gold standard for monitoring acute rejection is a Subendocardial Biopsy.
*   **Route:** This is typically performed via the **jugular vein** route.
*   **Frequency:** Biopsies are performed frequently in the early post-operative period (e.g., weekly) and then spaced out over time.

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
