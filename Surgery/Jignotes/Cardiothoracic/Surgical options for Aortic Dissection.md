---
status: pending
tags: []
subject: Surgery
topic: Cardiothoracic
up: 226
---

# Surgical options for Aortic Dissection

# Surgical Management of Aortic Dissection

**Aortic Dissection** is a life-threatening condition defined by a tear in the tunica intima of the aorta, allowing blood to surge into the media, separating the layers and creating a false lumen. Management is strictly dictated by the anatomical location of the dissection.

> [!warning] Diagram Alert
> Classification of Aortic Dissection showing Stanford A involving ascending aorta and Stanford B involving only descending aorta

## Classification and Therapeutic Approach

The choice of surgical intervention depends on the classification systems (DeBakey and Stanford).

| Feature | **Stanford Type A** | **Stanford Type B** |
| :--- | :--- | :--- |
| **Involvement** | Involves the **Ascending Aorta** (may extend to arch/descending). Includes DeBakey I and II. | Involves **Descending Aorta** only (distal to left subclavian artery). Includes DeBakey III. |
| **Primary Risk** | Rupture into pericardium (Cardiac Tamponade), coronary occlusion (Myocardial Infarction), acute aortic regurgitation. | Malperfusion of viscera/legs, rupture into pleura. |
| **Management** | **Emergency Surgery** is the standard of care. | **Medical Management** (BP control) is first-line. Surgery/Intervention reserved for complications. |

**Mnemonic for Classification:**
*   **Type A:** **A**ffects **A**scending aorta -> **A**ct fast (**A**cute surgery).
*   **Type B:** **B**elow left subclavian -> **B**lood pressure control (**B**eta-blockers).

---

## Pre-operative Management (Anti-impulse Therapy)

Before surgery, immediate stabilization is required to prevent propagation of the dissection:
*   **Goal:** Reduce shear stress on the aortic wall.
*   **Hemodynamic Targets:** Systolic BP 100–120 mmHg and Heart Rate < 60 bpm.
*   **Pharmacotherapy:** Intravenous beta-blockers (e.g., Esmolol or Labetalol) are the first line. Vasodilators (e.g., Nitroprusside) are added only if BP remains high *after* heart rate control to avoid reflex tachycardia.

---

## Surgical Management of Stanford Type A Dissection

**Principle:** Resect the intimal tear, obliterate the false lumen, and reconstitute the aorta with a synthetic graft. This usually requires [[Cardiopulmonary bypass]] (CPB).

### 1. Cannulation Strategies
Establishing CPB is critical. The site of cannulation matters:
*   **Axillary Artery Cannulation:** Currently preferred. It provides antegrade flow (physiological direction) and reduces the risk of retrograde embolization of atherosclerotic plaques compared to femoral cannulation.
*   **Femoral Artery Cannulation:** Historically common but carries a higher risk of retrograde dissection and stroke.
*   **Direct Aortic Cannulation:** Used if the ascending aorta has a segment free of dissection (rare).

### 2. Surgical Procedures
The extent of repair depends on root and valve involvement:

**A. Supracoronary Tube Graft Replacement**
*   **Indication:** Intimal tear is in the ascending aorta, but the Aortic root and Aortic valve are structurally normal.
*   **Technique:** The dissected segment of the ascending aorta is resected and replaced with a Dacron tube graft. The aortic valve is resuspended if necessary.

**B. Bentall Procedure (Composite Graft)**
*   **Indication:** Dissection involves the aortic root, annulus, or there is pre-existing aneurysmal disease/severe aortic regurgitation (e.g., [[Marfan syndrome]]).
*   **Technique:** The aortic valve, aortic root, and ascending aorta are removed en bloc. A composite graft (mechanical or biological valve attached to a tube graft) is sutured to the annulus. The Coronary ostia are mobilized and re-implanted (buttons) into the graft.

> [!warning] Diagram Alert
> Bentall Procedure showing composite graft with re-implanted coronary arteries

**C. Valve-Sparing Root Replacement**
*   **Indication:** Aortic root aneurysm/dissection with a structurally normal aortic valve (to avoid anticoagulation associated with mechanical valves).
*   **Techniques:**
    *   **David Procedure (Reimplantation):** The native valve is reimplanted *inside* a tube graft.
    *   **Yacoub Procedure (Remodeling):** The graft is tailored to create tongues that replace the sinuses of Valsalva.

**D. Arch Replacement**
*   If the tear extends into the Aortic arch, a Hemi-arch or Total Arch replacement is required.
*   **Requirement:** Requires **Deep Hypothermic Circulatory Arrest** (cooling patient to ~18°C) to protect the brain while blood flow is stopped to suture the arch vessels. Antegrade cerebral perfusion may be used for additional protection.

---

## Management of Stanford Type B Dissection

Uncomplicated Type B dissection is managed medically. Intervention is indicated only for **Complicated Type B Dissection**.

### 1. Indications for Intervention (Complicated Type B)
*   **Rupture** or impending rupture (e.g., saccular aneurysm formation).
*   **Malperfusion Syndrome:** Ischemia of kidneys, intestines, or legs due to branch vessel occlusion.
*   **Intractable Pain** or refractory hypertension.
*   **Rapid Expansion:** Aortic diameter > 5.5 cm or rapid growth.

### 2. Thoracic Endovascular Aortic Repair (TEVAR)
*   **Status:** Currently the gold standard for complicated Type B dissection.
*   **Mechanism:** A stent-graft is deployed via the Femoral artery to seal the primary entry tear in the descending aorta. This depressurizes the false lumen and encourages thrombosis of the false channel (aortic remodeling).
*   **Advantages:** Significantly lower morbidity/mortality compared to open surgery.

### 3. Open Surgical Repair
*   **Status:** Rarely performed now for Type B due to high morbidity; reserved for patients with connective tissue disorders (where stents may fail) or anatomy unsuitable for TEVAR.
*   **Technique:** Left Thoracotomy. Replacement of the descending aorta with a graft.
*   **Major Risk:** Paraplegia due to interruption of spinal cord blood supply (Adamkiewicz artery).

---

## Complications of Aortic Surgery

| System | Complication | Notes |
| :--- | :--- | :--- |
| **Neurological** | **Stroke** | Due to emboli or hypoperfusion during circulatory arrest. |
| | **Paraplegia** | Spinal cord ischemia (common in descending aorta repair/TEVAR). |
| **Cardiac** | **Myocardial Infarction** | Due to coronary ostial issues or demand ischemia. |
| **Bleeding** | **Coagulopathy** | Result of hypothermia and prolonged CPB time. |
| **Renal** | **Acute Kidney Injury** | Due to hypoperfusion or contrast nephropathy (in TEVAR/CT). |
| **Gastrointestinal** | **Bowel Ischemia** | Malperfusion of the Superior mesenteric artery. |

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
