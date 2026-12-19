---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Large Intestine
up: 378
---


# Angiodysplasia of the Colon

### Definition
Angiodysplasia refers to a localized vascular malformation of the intestine. It is an acquired degenerative lesion of the submucosal veins. It is characterized by dilated, thin-walled, tortuous vessels in the mucosa and submucosa. It is considered one of the major causes of lower gastrointestinal bleeding, particularly in the elderly population.

### Etiopathogenesis
The exact cause is unknown, but it is believed to be degenerative and associated with aging.
*   **Location:** Predominantly affects the right colon, specifically the caecum and ascending colon.
*   **Mechanism:**
    *   Chronic, low-grade obstruction of submucosal veins occurs as they penetrate the muscularis layers of the colon.
    *   This obstruction is caused by recurrent colonic distension and muscular contraction.
    *   According to the **Law of Laplace**, the wall tension is highest in the bowel segment with the widest diameter (the caecum), making it the most susceptible site for these vascular dilations.
*   **Microscopy:** The lesions consist of dilated submucosal veins and capillaries lined by endothelium with little or no smooth muscle support.

### Clinical Associations
Angiodysplasia is frequently associated with specific systemic conditions:
*   **Heyde’s syndrome:** The association between aortic valve stenosis and bleeding from colonic angiodysplasia. The high shear stress across the stenotic aortic valve causes an acquired deficiency of [[Platelets|von Willebrand factor]] (type 2A), leading to coagulopathy and bleeding. Aortic valve replacement often cures the bleeding diathesis.
*   **[[Chronic renal failure]]:** Uraemic patients have a higher incidence of angiodysplasia.
*   **[[von Willebrand disease]]:** Inherited bleeding disorders may coexist.

### Clinical Features
The condition is typically seen in patients over the age of 60.
*   **Painless Bleeding:** The hallmark symptom.
*   **Nature of Bleeding:**
    *   Can present as chronic, occult blood loss leading to iron deficiency anaemia.
    *   Can present as acute, massive [[haemorrhage]] manifesting as maroon-coloured stools or bright red blood per rectum if transit is rapid.
*   **Spontaneous Cessation:** In many cases (>90%), the bleeding stops spontaneously but is recurrent in nature.

> [!warning] Diagram Alert
> Draw a diagram of the colon showing the caecum. Highlight a 'fern-like' or 'spider-like' vascular tuft on the mucosal surface representing angiodysplasia.

### Diagnosis and Investigations
Diagnosis can be challenging as lesions are small (usually <5mm) and may not be bleeding actively at the time of examination.

| Investigation | Findings / Utility |
| :--- | :--- |
| **Colonoscopy** | **Primary diagnostic tool.** Lesions appear as small, flat, cherry-red spots or fern-like patterns. Transillumination through the caecal wall may demonstrate the vascular tuft. *Note: Poor bowel preparation often obscures these lesions.* |
| **CT Angiography** | Useful in acute massive bleeding. Allows localization if the bleeding rate is rapid (>0.5 ml/min). |
| **Mesenteric Angiography** | Selective angiography of the superior mesenteric artery. Signs include: <br>1. Early venous filling (arteriovenous shunting). <br>2. A vascular tuft of abnormal vessels. <br>3. Delayed emptying of the draining vein. |
| **Radioisotope Scans** | Using Technetium-99m labelled RBCs. Can detect bleeding at lower rates (0.1 ml/min) but localization is less precise than angiography. |
| **Capsule Endoscopy** | Useful for identifying angiodysplasia in the small intestine if colonoscopy and gastroscopy are negative. |

### Differential Diagnosis
It is crucial to distinguish angiodysplasia from other causes of lower GI bleeding:
*   **[[Diverticular disease]]:** Commonest cause of massive lower GI bleed.
*   **Carcinoma of the colon:** Must be ruled out in elderly patients with anaemia.
*   **Colonic polyps:** Can ulcerate and bleed.
*   **Ischaemic colitis:** Usually associated with pain.
*   **[[Haemorrhoids]]:** Common cause of bright red bleeding.

### Management
The management depends on the severity of bleeding and the patient's stability.

#### 1. Resuscitation
*   Stabilize the patient using the **ABCDE approach** (Airway, Breathing, Circulation).
*   Intravenous fluids and blood transfusion if hemodynamically unstable.

#### 2. Endoscopic Therapy
This is the first-line treatment for accessible lesions identified during colonoscopy.
*   **Argon Plasma Coagulation (APC):** The preferred method for cauterizing the superficial vascular lesions.
*   **Other modalities:** Laser photocoagulation, electrocautery, or application of haemostatic clips.

#### 3. Interventional Radiology
*   **Embolization:** If extravasation is seen on angiography, super-selective embolization can be performed to stop bleeding.

#### 4. Surgery
Surgery is reserved for cases where endoscopic or angiographic control fails, or for recurrent severe bleeding.
*   **Right hemicolectomy:** The procedure of choice when the bleeding source is localized to the right colon (caecum/ascending colon).
*   **Subtotal colectomy:** May be necessary if the exact site of bleeding cannot be localized despite on-table colonoscopy, to remove all potential sites of angiodysplasia.

#### 5. Medical Management
*   **Hormonal therapy:** Estrogen-progesterone therapy has been used but efficacy is controversial.
*   **Octreotide:** Somatostatin analogues may help in refractory cases.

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
