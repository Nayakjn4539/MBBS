---
status: pending
tags: []
subject: Surgery
topic: Cardiothoracic
up: 225
---

# Aortic Dissection

### Definition and Pathophysiology
Aortic dissection is often referred to as a "dissecting aneurysm," but this is a misnomer; it is not a true aneurysm but a dissection of the vessel wall.
*   **Mechanism:** It occurs due to a tear in the tunica intima, creating a channel within the tunica media of the aorta.
*   **Propagation:** Blood enters the wall through the intimal tear, separating the layers and creating a false lumen.
*   **Result:** This can lead to blockage of tributary vessels, rupture, or acute aortic insufficiency.

### Etiology and Risk Factors
*   **Hypertension:** The most common associated factor.
*   **Connective Tissue Disorders:** [[Marfan syndrome]], [[Ehlers-Danlos syndrome]].
*   **Congenital Heart Disease:** Bicuspid aortic valve.
*   **Trauma:** Deceleration injuries (e.g., road traffic accidents).
*   **Pregnancy:** Increased risk during the third trimester and postpartum.
*   **Iatrogenic:** Complication of catheterization or aortic surgery.
*   **Atherosclerosis:** Often present, leading to penetrating ulcers.

---

### Classification systems
Classification is critical for determining management (Surgical vs. Medical).

> [!warning] Diagram Alert
> Draw a diagram showing the aorta. Type I starts in ascending and goes to descending. Type II is confined to ascending. Type III starts distal to subclavian and involves descending aorta

| Classification System | Type | Description |
| :--- | :--- | :--- |
| **DeBakey** | **Type I** | Involves both the **Ascending** and **Descending** aorta. |
| | **Type II** | Involves **Only the Ascending** aorta. |
| | **Type III** | Involves **Only the Descending** aorta (distal to left subclavian artery). |
| **Stanford** | **Type A** | Involves the **Ascending** aorta (includes DeBakey I and II). **Surgical Emergency**. |
| | **Type B** | Involves **Only the Descending** aorta (DeBakey III). Usually Medical Management. |

---

### Clinical Features
The presentation is often dramatic and sudden.
*   **Pain:**
    *   **Character:** Excruciating, tearing, or ripping sensation.
    *   **Onset:** Sudden and severe from the start.
    *   **Radiation:** Radiates to the back (interscapular region) or chest.
*   **Ischemia:** Blockage of different vessels by the flap leads to specific organ dysfunction.
    *   **Coronary arteries:** Myocardial infarction (usually Inferior MI due to RCA involvement).
    *   **Carotid arteries:** [[Stroke and Rheumatic Heart Disease|Stroke]], [[syncope]], or hemiplegia.
    *   **Subclavian artery:** Pulse deficit, blood pressure differential between arms (>20 mmHg).
    *   **Mesenteric/Renal arteries:** Abdominal pain, acute [[Acute renal failure|renal failure]].
    *   **Iliac arteries:** Limb ischemia, acute lower limb pain.
*   **Neurological:** Paraplegia (spinal artery involvement).
*   **Cardiovascular Signs:**
    *   New-onset [[Aortic Regurgitation]] (diastolic murmur).
    *   Hypotension/Shock (if rupture into pericardium or pleura).
    *   **Tracheal Tug:** Downward tug felt on the trachea with each heartbeat (aneurysm of the arch).

### Investigations

**1. Imaging**
*   **Chest X-Ray (CXR):**
    *   **Widening of the mediastinum**.
    *   Depression of the left main bronchus.
    *   Pleural effusion (usually left-sided due to leak).
*   **CT Angiography (CTA):**
    *   **Investigation of Choice (IOC)** in **stable** patients.
    *   Visualizes the intimal flap, true vs. false lumen, and extent of dissection.
*   **Transesophageal Echocardiography (TEE):**
    *   **IOC in unstable patients**.
    *   Can be performed at the bedside or in the OT.
    *   Excellent for visualizing the aortic root and valve competence.

**2. Electrocardiogram (ECG)**
*   Usually done to rule out Myocardial Infarction (can coexist if dissection involves coronary ostia).

---

### Management

#### Initial Resuscitation (Medical Management)
Immediate stabilization is required for all patients.
*   **Permissive Hypotension:** Control blood pressure to minimize shear stress on the aortic wall.
*   **Beta-Blockers:** First-line therapy. IV Esmolol is preferred due to its short half-life.
    *   *Goal:* Reduce heart rate (<60 bpm) and Systolic BP (100–120 mmHg).
*   **Analgesia:** IV Morphine for pain control.

#### Definitive Management (Based on Stanford Classification)

**1. Stanford Type A (Ascending Aorta)**
*   **Surgical Emergency:** High mortality if untreated (1-2% per hour).
*   **Procedure:**
    *   Establish [[Cardiopulmonary Bypass]] (CPB).
    *   Excision of the intimal tear and replacement of the ascending aorta with a synthetic graft (e.g., Dacron).
    *   **Bentall’s Operation:** If the aortic root and valve are damaged, a composite graft (valve + tube) is used, and coronary arteries are reimplanted.
    *   **Valve-Sparing Root Replacement:** (e.g., David or Yacoub procedures) if the valve leaflets are normal but the root is dilated.
    *   **Arch Replacement:** If the dissection extends into the arch, hemi-arch or total arch replacement is performed under circulatory arrest.

**2. Stanford Type B (Descending Aorta)**
*   **Uncomplicated:**
    *   **Medical Management:** Strict BP control (Beta-blockers) and monitoring in ICU.
*   **Complicated:** (Rupture, malperfusion of organs/limbs, rapid expansion, intractable pain).
    *   **TEVAR (Thoracic Endovascular Aortic Repair):** Placement of a stent-graft via the femoral artery to cover the entry tear. This is preferred over open surgery for Type B due to lower morbidity.
    *   **Open Surgery:** Reserved for patients unsuitable for TEVAR (anatomy) or connective tissue disorders.

### Complications
*   **Rupture:** Into the pericardium (causing cardiac tamponade), pleural space (hemothorax), or mediastinum.
*   **Malperfusion Syndromes:** Stroke, spinal cord ischemia (paraplegia), renal failure, mesenteric ischemia.
*   **Aortic Valve Incompetence:** Leading to acute heart failure.
*   **Aneurysm Formation:** Chronic dilation of the false lumen over time.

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
