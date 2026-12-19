---
status: pending
tags: []
subject: Surgery
topic: Transplant-Lung
up: 473
---

### Surgical Techniques for Lung Transplantation

**Lung transplantation** is a complex procedure performed for end-stage lung diseases such as [[cystic fibrosis]], interstitial lung disease, and [[emphysema]]. The procedure involves meticulous preparation of both the donor organ and the recipient, followed by a specific sequence of anastomoses.

#### 1. Preparation of the Donor Lung
Before implantation, the donor lung requires careful preparation, typically performed on a "back-table" in the operating room while the recipient is being prepared.

*   **Microbiology:** Bronchial cultures are obtained to guide post-transplant antibiotic therapy.
*   **Dissection:** The surgeon dissects the bronchus, pulmonary arteries, and the left atrial cuff (into which the two pulmonary veins drain).
*   **Bronchial Trimming:** The donor bronchus should be cut short, leaving only one or two rings proximal to the bifurcation into the upper and lower lobe bronchi.
    *   *Reasoning:* This is critical to minimize **ischemia** at the anastomosis site, as the donor airway relies on retrograde collateral blood flow.

#### 2. Preparation of the Recipient
*   **Anesthesia:** A double-lumen endotracheal tube is typically used to protect the underlying lung and allow for single-lung ventilation during the procedure.
*   **Hilar Dissection:** The recipient's hilum is prepared by circumferentially opening the pericardium. This maneuver mobilizes the left atrium and pulmonary artery to facilitate anastomosis.
*   **Lymph Nodes:** Mediastinal lymph nodes may require excision to create sufficient space and facilitate the transplant.
*   **Vascular Control:** The bronchial arteries are ligated to prevent significant bleeding.
*   **Bronchial Handling:** Unlike the donor side, denudation (stripping of blood supply) of the recipient bronchus must be avoided to limit local ischemia at the site of the anastomosis.
*   **Irrigation:** The pleural space is liberally irrigated with antibiotic or aseptic solutions prior to implantation.

#### 3. Implantation and Anastomosis Sequence
The implantation is conducted by sequentially creating anastomoses. The standard order of connection is vital for surgical exposure and hemodynamic stability.

> [!warning] Diagram Alert
> Illustration showing the hilar structures of the lung (Bronchus, Pulmonary Artery, Pulmonary Veins) and the order of anastomosis

**The Sequence of Anastomosis:**
1.  **Bronchial Anastomosis:** The bronchus is connected first.
2.  **Atrial Anastomosis:** The left atrial cuff of the donor lung is anastomosed to the left atrium of the recipient.
3.  **Arterial Anastomosis:** The pulmonary artery is connected last.

**Mnemonic for Anastomosis Order:**
**"B-A-A"** (Like a sheep)
*   **B**ronchus
*   **A**trium (Left)
*   **A**rtery (Pulmonary)

#### 4. Reperfusion Management
Once the anastomoses are complete, but prior to reperfusion (restoring blood flow to the new lung), specific pharmacological intervention is required to modulate the immune and inflammatory response.

*   **Steroids:** 500 mg of intravenous methylprednisolone is administered prior to reperfusion.

#### 5. Combined Heart-Lung Transplantation
In cases involving [[pulmonary hypertension]] associated with [[congenital heart disease]], a combined heart-lung transplant may be indicated. The sequence of anastomosis differs for this block of organs.

**Sequence of Anastomosis (Heart-Lung):**
1.  Left atrium
2.  Right atrium
3.  Pulmonary artery
4.  Aorta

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
