---
status: pending
tags: []
subject: Pediatrics
topic: Rheumatological Disorders
up: 451
---

# behcets's disease

### Epidemiology and Demographics
* **Prevalence:** [[Behçet's disease]] is a rare condition in regions like the United Kingdom but is significantly more common in the **Middle East**, **Japan**, and particularly **Turkey**. 
* **Age of Onset:** It typically presents in adolescents between **10 and 16 years of age** and runs a chronic course continuing into adulthood.

### Clinical Manifestations
Behçet's disease is a multisystem [[vasculitis]] characterized by a classic triad of symptoms, alongside various other systemic involvements.

#### The Classic Triad
1. **[[Recurrent aphthous stomatitis]]**: Painful [[oral ulcers]] are often the primary and most consistent presenting feature. 
2. **Genital ulceration**: Painful sores in the genital region.
3. **Severe [[anterior uveitis]]**: Inflammation of the middle layer of the eye, which can threaten vision if untreated.

#### Cutaneous and Systemic Features
* **Skin Manifestations:** Patients frequently develop [[erythema nodosum]] (tender, red nodules usually on the shins) and other forms of skin ulcers.
* **Gastrointestinal (GI) System:** GI involvement is common and the clinical and endoscopic picture often closely resembles [[inflammatory bowel disease]].
* **Vascular and Neurological System:** The core pathology is an underlying vasculitis that strongly predisposes the patient to widespread vascular complications:
    * **Venous thrombosis** (including systemic involvement as a known cause of cerebral venous sinus thrombosis).
    * **Aneurysm formation** in arterial vessels.

> [!warning] Diagram Alert
> flowchart showing the multisystem clinical manifestations of behcet's disease including oral, genital, ocular, cutaneous, gi, and vascular findings

### Treatment and Management
The therapeutic approach depends on the severity of the disease and the specific organ systems involved. Treatment aims to suppress the autoimmune and vasculitic processes.

| Pharmacotherapy | Indication / Role in Management |
| :--- | :--- |
| **Colchicine** | Very useful as a first-line agent specifically for managing **recurrent oral ulceration**. |
| **Steroids** and **[[Methotrexate]]** | Used in combination as an effective baseline therapy for controlling the systemic disease process and vasculitis in many cases. |
| **[[Cyclophosphamide]]** | Reserved for severe, life-threatening, or refractory cases that require stronger **[[immunosuppression]]**. |

### Mnemonic
To remember the core triad and key systemic features of Behçet's disease, remember the acronym **VOGUE**:
* **V** - **Vasculitis** / **Venous thrombosis**
* **O** - **Oral ulcers** (Recurrent aphthous stomatitis)
* **G** - **Genital ulcers**
* **U** - **Uveitis** (Anterior)
* **E** - **Erythema nodosum**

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
