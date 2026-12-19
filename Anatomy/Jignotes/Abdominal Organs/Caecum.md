---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 661
---
# Caecum

### General Features and Dimensions
The Caecum is a large blind sac that forms the commencement of the large intestine. 
*   **Location:** It is situated in the right iliac fossa, lying above the lateral half of the inguinal ligament. 
*   **Dimensions:** It measures approximately 6 cm in length and 7.5 cm in breadth. It is one of the few organs in the human body that has a greater width than length, sharing this characteristic with the prostate, pons, and pituitary gland.

### Morphological Development and Types
*   **Embryological Origin:** It develops from the cecal bud, which arises from the postarterial segment of the midgut loop. 
*   **Shape Alteration:** Initially, the vermiform appendix arises directly from the apex of the caecum. However, due to the rapid and unequal growth of the lateral wall of the caecum during development, the attachment site of the appendix shifts to the posteromedial wall.
*   **Anomalies of Descent:** During gut rotation and fixation, errors in the descent of the caecum can lead to positional anomalies, resulting in the following types/positions,:
    1.  *Subhepatic caecum* (failure to descend, remaining under the liver)
    2.  *Lumbar caecum*
    3.  *Pelvic caecum* (descending too far into the true pelvis)

### Anatomical Relations
The relations of the caecum are highly clinically relevant, especially during surgical procedures in the right iliac fossa.

| Aspect | Associated Structures |
| :--- | :--- |
| **Anterior** | Coils of the small intestine and the anterior abdominal wall. |
| **Posterior** | **Muscles:** Right [[Psoas major]] and iliacus. <br> **Nerves:** Genitofemoral nerve, femoral nerve, and the lateral cutaneous nerve of the thigh (all on the right side). <br> **Vessels:** Right testicular or ovarian vessels. <br> **Other:** Vermiform appendix lying in the retrocaecal recess. |
| **Superior** | Continuous with the ascending colon. |
| **Medial** | Terminal ileum at the caecocolic junction. |
| **Posteromedial** | Vermiform appendix. |

*Mnemonic for Posterior Relations:* **PIG FeL** – **P**soas, **I**liacus, **G**enitofemoral nerve, **Fe**moral nerve, **L**ateral cutaneous nerve of the thigh.

### Interior of the Caecum
*   **Ileocaecal Orifice:** Located medially where the ileum enters the large intestine. It presents with a labial form (ileocaecal lips) creating a valve-like structure that prevents reflux.
*   **Appendicular Orifice:** Located on the posteromedial wall, generally about 2 cm below the ileocaecal orifice. 
*   **Taenia Coli:** The outer longitudinal muscle coat of the large intestine condenses to form three bands called taeniae coli, which run along the caecum and converge exactly at the base of the appendix.

> [!warning] Diagram Alert
> Anatomical relations and interior structures of the caecum including the ileocaecal valve and appendicular orifice

### Blood Supply and Lymphatic Drainage
| System | Details |
| :--- | :--- |
| **Arterial Supply** | Supplied by the anterior and posterior caecal arteries, which are terminal branches of the Ileocolic artery. |
| **Venous Drainage** | Caecal veins drain corresponding to the arteries into the ileocolic vein, which ultimately empties into the [[Superior mesenteric vein]]. |
| **Lymphatic Drainage**| Lymph drains into the ileocolic lymph nodes, following the course of the ileocolic blood vessels. |

### Nerve Supply
Because the caecum is a derivative of the embryonic midgut, its nerve supply follows the midgut pattern:
*   **Sympathetic Innervation:** Derived from the **T11 to L1** spinal segments.
*   **Parasympathetic Innervation:** Supplied by the **Vagus nerve**.

### Clinical Correlation
*   **Inflammation:** Inflammation of the caecum is known clinically as *caecitis* or *typhlitis*. 
*   **Infections:** The caecum is commonly involved in Amoebiasis, which causes amoebic dysentery. It is also a very common site for intestinal tuberculosis (specifically Ileocaecal junction tuberculosis). 
*   **Malignancy:** The caecum is a frequent site for carcinoma of the large bowel. 
*   **Volvulus:** If the caecum and the adjoining ascending colon maintain a mesentery and are abnormally mobile (failure of retroperitoneal fixation), the loop may twist upon itself resulting in a caecal volvulus, leading to intestinal obstruction and vascular compromise.

---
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
