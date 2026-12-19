---
status: pending
tags: []
subject: Physiology
topic: Bone Marrow And Hemopoiesis
up: 409
---

# Types of Bone Marrow

### Bone Marrow
Bone marrow is the primary site of normal hemopoiesis (or hematopoiesis) after birth. It is a highly active tissue responsible for generating billions of blood cells daily to maintain Functional Organization Of The Human Body And Control Of Internal Environment and respond to increased demands such as hemorrhage or infections.

There are three distinct types of bone marrow: **Red Marrow**, **Yellow Marrow**, and **White Marrow**.

---

### 1. Red Marrow
The red marrow is the hemopoietically active marrow and derives its red color from the abundance of [[blood vessels]] and active blood-forming cells.

#### Structure and Architecture
*   **Vascular Supply**: Highly vascularized, containing numerous sinusoidal capillaries (or vascular sinuses).
*   **Marrow Stroma**: Consists of a network of sinuses originating at the endosteum from cortical capillaries and terminating in collecting vessels that enter the systemic circulation. Hemopoiesis takes place in the intersinus spaces.
*   **Trilaminar Sinus Wall**:
    1.  **Endothelial cells**
    2.  **Thin basement membrane**
    3.  **Adventitial reticular cells**: These are [[Scleroderma|fibroblasts]] capable of transforming into adipocytes ([[Adipocyte Differentiation|fat cells]]).
*   **Cytokine Production**: The [[Mechanisms maintining Fluidity of Blood\|endothelium]] and reticular cells serve as critical sources of [[Cytokines|cytokines]] that profoundly influence the hemopoietic process.
*   **Cellular Components**: All types of precursor cells (e.g., blast cells, progenitor cells, megakaryocytes) reside within the bone marrow trabeculae. [[Red Cells|Red blood cells]] specifically develop from specialized areas called **erythroid nests**.

#### Distribution and Aging
*   **At Birth**: Present in the medullary cavity of almost all bones.
*   **Adulthood (20–30 years)**: Progressive fatty degeneration occurs with age. The active red marrow ceases functioning in the shafts of long bones and becomes restricted to membranous bones and specific axial regions.
*   **Adult Sites of Red Marrow**: 
    *   Skull bones
    *   Vertebrae
    *   Sternum
    *   Ribs
    *   Clavicles
    *   Pelvic bones (pelvic girdle)
    *   Ends (epiphyses) of the humerus and femur.

> **Mnemonic for Adult Red Marrow Sites:**
> **S**ome **P**eople **R**eally **E**njoy **V**ery **C**old **S**odas
> **S**kull, **P**elvic bones, **R**ibs, **E**nds of humerus/femur, **V**ertebrae, **C**lavicles, **S**ternum

> [!warning] Diagram Alert
> A structural organization diagram of red bone marrow showing sinusoidal capillaries, marrow stroma, erythroid nests, megakaryocytes, and fat cells.

---

### 2. Yellow Marrow
The yellow marrow is essentially inactive in terms of blood cell production and is primarily composed of fat.

#### Characteristics
*   **Composition**: Contains far fewer blood vessels than red marrow and consists predominantly of fat cells (adipocytes) and fibro-fatty tissue.
*   **Development**: Progressively replaces hematopoietic cells in the bones of the hands, feet, legs, and arms by approximately 20 years of age.
*   **Reversibility**: Under conditions of prolonged physiological demand (e.g., chronic hemolytic anemia or severe blood loss), yellow marrow retains the capability to revert back into hemopoietically active red marrow to supplement blood cell production.

---

### 3. White Marrow
White marrow represents a further degenerative stage of bone marrow found typically in advanced age.
*   **Pathophysiology**: In very old individuals, the fat tissue of the yellow marrow undergoes a gelatinous transformation into a mucoid material. 
*   **Function**: Completely inactive and represents an age-related structural change.

---

### Differences Between Red and Yellow Bone Marrow

| Feature | Red Marrow | Yellow Marrow |
| :--- | :--- | :--- |
| **Color & Activity** | Red in color; contains active hemopoietic tissue. | Yellow in color; inactive marrow. |
| **Cellularity** | Highly cellular; contains all types of hemopoietic cells ([[Haematopoetic Stem cell transplantation\|stem cells]], blast cells, etc.). | Very low cellularity; consists primarily of fat cells and fibro-fatty tissue. |
| **Vascularity** | Highly vascularized with many sinusoidal capillaries. | Poorly vascularized with few blood vessels. |
| **Primary Sites (Adults)** | Restricted to vertebrae, sternum, ribs, clavicles, pelvic bones, skull, and ends of humerus and femur. | Found in all other bones, including the shafts of long bones and distal extremities (hands/feet). |
| **Response to Stress** | Naturally increases production rate during stress. | Capable of reverting to active red marrow under extreme, prolonged demand (e.g., chronic hemolytic anemia). |

---

### [[Acute Lymphoblastic Leukemia#Bone Marrow Examination|Bone Marrow Examination]]
Analyzing the marrow types and cell populations is a critical diagnostic tool in hematology.
*   **Purpose**: To evaluate marrow cellularity (normocellular, hypercellular, hypocellular), myeloid-erythroid ratio (normal is 3:1), and the presence of abnormal cells (e.g., metastatic tumor cells, plasma cells, malaria parasites, Leishman-Donovan bodies).
*   **Procedures**: Bone marrow aspiration (often using a Salah Needle) and bone marrow trephine biopsy.
*   **Common Sites**: Sternum (sternal puncture), iliac crest (preferred in children), and spinous process of lumbar vertebrae. In infants, the upper end of the tibia is an ideal site.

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
