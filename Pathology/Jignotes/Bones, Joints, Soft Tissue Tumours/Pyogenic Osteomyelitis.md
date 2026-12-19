---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 955
---

# Pyogenic Osteomyelitis

Pyogenic osteomyelitis is defined as the bacterial infection of the bone and bone marrow. It is a destructive inflammatory process that most frequently targets children and young adults. 

### Aetiology and Modes of Spread

The infection is typically caused by pyogenic (pus-forming) bacteria. The microorganisms can reach the bone through three primary routes:
*   **Haematogenous spread**: Most common route, where bacteria travel through the bloodstream from a distant infectious focus.
*   **Contiguous spread**: Extension from an adjacent site of infection into the bone.
*   **Direct implantation**: Introduction of bacteria directly into the bone tissue following compound fractures or orthopaedic surgeries.

### Pathogenesis (Sequence of Events)

The basic pathologic changes in any stage of osteomyelitis involve suppuration, ischaemic necrosis, healing by [[fibrosis]], and bony repair. The sequence of events leading to bone destruction and repair is highly characteristic:

1.  **Initial Infection**: The infection typically begins in the metaphyseal end of the marrow cavity, which rapidly becomes occupied by pus. 
2.  **Microabscess Expansion**: A microabscess forms in a vascular loop within the bone marrow, expanding and stimulating the resorption of adjacent bony trabeculae.
3.  **Increased Intraosseous Pressure**: The accumulation of pus increases tension within the marrow cavity, driving the infection outward into the endosteum, haversian canal, and Volkmann's canal, resulting in periosteitis.
4.  **Ischaemic Necrosis**: As the abscess expands further, the blood supply is compromised, leading to necrosis of the cortex. This dead, necrotic fragment of bone is called the **sequestrum**.
5.  **Reactive Bone Formation**: The periosteum attempts to repair the defect by forming viable new reactive bone surrounding the sequestrum; this newly formed shell of bone is called the **involucrum**.
6.  **Sinus Tract Formation**: The persistent suppuration can cause rupture of the periosteum, leading to the formation of a draining sinus that tracks to the skin. Infection may also extend into the joint space or epiphysis.

*Note on Vertebral Involvement:* In vertebral pyogenic osteomyelitis, the infection usually originates from the intervertebral disc (discitis) and subsequently spreads to involve the adjacent vertebral bodies.

> [!warning] Diagram Alert
> pathogenesis of pyogenic osteomyelitis showing microabscess formation, development of the dead bone sequestrum, the surrounding reactive bone involucrum, and eventual rupture forming a draining sinus

### Morphologic Features

The morphological presentation varies depending on the duration and chronicity of the infectious process.

| Feature | Acute Osteomyelitis | Chronic Suppurative Osteomyelitis |
| :--- | :--- | :--- |
| **Gross Appearance** | Bone marrow is congested and filled with purulent exudate. | Presence of necrotic bone fragments and extensive purulent inflammatory exudate. |
| **Microscopy** | Marked [[congestion]], oedema, and an abundant exudate of [[Leukocyte Classification#Neutrophils\|neutrophils]]. | Fragments of dead bone surrounded by chronic inflammatory cells (with a predominance of plasma cells). |
| **Special Features** | Localised acute lesions may be walled off by fibrous tissue and granulation tissue to form a **[[Brodie's abscess]]**. | Foreign body giant cells may be seen reacting to the necrotic bone tissue. |

### Clinical Features & Diagnosis

*   Patients typically present with fever, leucocytosis, and severe throbbing pain over the affected region.
*   *Differential Diagnosis:* [[Ewing sarcoma]] must be considered, as it can present with a very similar clinical picture (fever, local pain, swelling, and leucocytosis).

### Complications

Long-standing or severe pyogenic osteomyelitis can lead to severe local and systemic consequences. 

> **Mnemonic for Complications: SPACES**
> *   **S**epticaemia / **S**quamous cell carcinoma (in a chronic nonhealing ulcer, known as a **Marjolin ulcer**)
> *   **P**athologic fractures
> *   **A**rthritis ([[suppurative arthritis]]) / **A**nkylosis (secondary fibrosis and fusion of the joint)
> *   **C**ord compression (in vertebral osteomyelitis causing vertebral collapse, paravertebral abscess, or epidural abscess leading to neurologic deficits)
> *   **E**ndocarditis
> *   **S**econdary amyloidosis (due to chronic inflammation over a long period)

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
