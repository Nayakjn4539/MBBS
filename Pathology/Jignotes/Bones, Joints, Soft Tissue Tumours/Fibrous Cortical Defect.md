---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 966
---

# Fibrous Cortical Defect

*Note: The provided sources mention fibrous cortical defect and [[non-ossifying fibroma]] primarily in the index and as differentials for [[giant cell tumour]]. The detailed pathology notes provided below include information from outside of the given sources to ensure a complete, exam-ready response; you may want to independently verify this information.*

### **Fibrous Cortical Defect (FCD) / Non-Ossifying Fibroma (NOF)**

#### **Definition and Concept**
A fibrous cortical defect is a very common, benign, developmental, tumour-like lesion of bone. It is characterized by a localized proliferation of fibrous tissue interspersed with multinucleated giant cells within the bone cortex.
*   **Terminology Note:** When the lesion is small (typically < 3 cm) and confined to the cortex, it is termed a fibrous cortical defect. When the lesion grows larger (> 3 cm), extends into the medullary cavity, and potentially causes symptoms, it is classified as a non-ossifying fibroma (NOF) or metaphyseal fibrous defect. 

#### **Epidemiology and Clinical Features**
*   **Incidence:** Extremely common; estimated to occur in 30% to 50% of all normal children and adolescents.
*   **Age:** Predominantly seen in the first two decades of life (ages 2 to 15 years).
*   **Symptoms:** 
    *   **FCD:** Vast majority are completely asymptomatic and discovered incidentally on radiographs obtained for other reasons (e.g., trauma).
    *   **NOF:** Larger lesions may cause localized bone pain or present with a pathologic fracture.

#### **Common Anatomic Locations**
Arises almost exclusively in the **metaphysis of long bones**.
*   Most frequent sites: Distal femur, proximal tibia, and distal tibia (around the knee).
*   Less common: Fibula, humerus.

> [!warning] Diagram Alert
> Diagram of a long bone showing an eccentric, radiolucent, lobulated lesion in the metaphysis near the knee joint.

#### **Radiological Findings**
Radiography plays a crucial role in the diagnosis.
*   **Appearance:** Eccentric, well-circumscribed, intracortical, radiolucent (lytic) lesion.
*   **Shape:** Often multi-loculated or lobulated.
*   **Margins:** Surrounded by a thin, distinct rim of sclerotic bone.
*   **Axis:** The long axis of the lesion is characteristically parallel to the long axis of the bone.

#### **Pathology: Gross and Microscopic Features**

**Gross Morphology**
*   The defect appears as a well-demarcated, granular, and fleshy mass.
*   **Colour:** Varies from grey-yellow to yellow-brown (due to the presence of [[lipids]]) or red-brown (due to haemosiderin).

**Microscopic Features**
| Feature | Histological Description |
| :--- | :--- |
| **Cellular Pattern** | Cellular proliferation of benign, spindle-shaped [[Scleroderma\|fibroblasts]] arranged in a distinct **storiform pattern** (cartwheel or matted pattern). |
| **Giant Cells** | Scattered **osteoclast-like multinucleated giant cells** are consistently present. |
| **Macrophages** | Clusters of foamy macrophages (lipid-laden histiocytes) and haemosiderin-laden macrophages are frequent. |
| **Background Stroma** | Minimal to moderate collagenous stroma. |
| **Atypia / Mitosis** | **No cellular atypia**. Mitotic figures may be present but are completely normal. |
| **Bone Formation** | Characteristically, there is **no true [[osteoid]] or reactive bone formation** within the lesion itself. |

#### **Differential Diagnosis**
A fibrous cortical defect / non-ossifying fibroma must be distinguished from other bone lesions:
1.  **Giant cell tumour (Osteoclastoma):** Occurs in the epiphysis (after growth plate closure), typically 20-40 years, lacks the prominent storiform pattern, more aggressive.
2.  **[[Fibrous dysplasia]]:** Shows irregular woven bone trabeculae ("Chinese letter" pattern) in a fibrous stroma; lacks prominent foamy macrophages and giant cells.
3.  **[[Aneurysmal bone cyst]]:** Features blood-filled cystic spaces lacking an endothelial lining.

#### **Prognosis and Treatment**
*   **Natural History:** Excellent prognosis. Most lesions are self-limiting and undergo spontaneous regression. They gradually calcify, ossify, and are replaced by normal cortical bone as the child reaches skeletal maturity.
*   **Treatment:** 
    *   *Small/Asymptomatic:* Observation and reassurance.
    *   *Large/Symptomatic (NOF) or High Fracture Risk:* Curettage and bone grafting.

#### **Mnemonic**
To remember the key features of **FCD/NOF**, use the mnemonic **FIBROMA**:
*   **F** - Foamy macrophages & Fibroblasts
*   **I** - Incidental finding (usually asymptomatic)
*   **B** - Benign
*   **R** - Resolves spontaneously (ossifies over time)
*   **O** - Osteoclast-like giant cells present
*   **M** - Metaphysis of long bones (mostly lower limb)
*   **A** - Axis is parallel to the long bone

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
