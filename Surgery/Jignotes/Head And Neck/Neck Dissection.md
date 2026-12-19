---
status: pending
tags: []
subject: Surgery
topic: Head And Neck
up: 119.1
Date: 2026-10-21
Time: 17:47
video link:
---
# Neck Dissection
## 1. Introduction & Cervical Lymph Node Anatomy
**Neck dissection** refers to the surgical clearance of fibrofatty tissue and lymph nodes from the anatomical compartments of the neck. It plays a central role in the staging, prognostic evaluation, and therapeutic management of head and neck malignancies (including oral cavity, pharyngeal, laryngeal, thyroid, and salivary gland cancers).

Anatomically, the cervical lymph nodes are organized into **seven standardized levels** according to the _Memorial Sloan Kettering Cancer Center (MSKCC)_ and _AJCC_ staging systems:

>[!Warning] Diagram alert: 
>Anatomical levels of cervical lymph nodes I to VII and their boundaries

### Cervical Lymph Node Levels (I – VII)

|Level|Name of Nodal Group|Anatomical Boundaries|Drainage Regions|
|:--|:--|:--|:--|
|**Level Ia**|Submental|Bounded by the anterior bellies of the digastric muscles and the hyoid bone.|Central lower lip, floor of mouth, apex of tongue.|
|**Level Ib**|Submandibular|Bounded by the body of the mandible and the anterior/posterior bellies of digastric.|Cheek, side of nose, upper lip, outer lower lip, gums, side of tongue.|
|**Level II**|Upper Deep Cervical (Upper Jugular)|Base of skull down to the hyoid bone; laterally from lateral margin of sternohyoid to posterior border of SCM. Subdivided by the Spinal Accessory Nerve (SAN) into **IIa** (anterior/inferior to SAN) and **IIb** (posterior/superior to SAN).|Oral cavity, nasal cavity, nasopharynx, oropharynx, hypopharynx, larynx, salivary glands.|
|**Level III**|Middle Deep Cervical (Middle Jugular)|From the level of the hyoid bone superiorly to the omohyoid muscle / cricothyroid membrane inferiorly.|Oral cavity, oropharynx, hypopharynx, larynx, thyroid.|
|**Level IV**|Lower Deep Cervical (Lower Jugular)|From the omohyoid muscle / cricothyroid membrane superiorly to the clavicle inferiorly.|Oropharynx, hypopharynx, larynx, thyroid, cervical esophagus.|
|**Level V**|Posterior Triangle Group|Bounded by posterior border of SCM, anterior border of trapezius, and clavicle below. Subdivided by SAN into **Va** (above SAN) and **Vb** (below SAN).|Nasopharynx, scalp, skin, thyroid, infraclavicular primaries (breast, lung, GI).|
|**Level VI**|Central Compartment|Visceral compartment bounded by hyoid bone superiorly, suprasternal notch inferiorly, and carotid sheaths laterally (pretracheal, paratracheal, prelaryngeal/Delphian nodes).|Thyroid, larynx, hypopharynx, cervical esophagus.|
|**Level VII**|Superior Mediastinal|Nodes inferior to the suprasternal notch extending down to the innominate (brachiocephalic) artery.|Thyroid, esophagus, mediastinal structures.|

---

## 2. Classification of Neck Dissection

Neck dissections are classified based on the extent of nodal level clearance and whether non-lymphatic structures are excised or preserved.
>[!Warning] Diagram alert: 
>Flowchart for classification of neck dissection into radical modified radical selective and extended types
```mermaid
flowchart TD
    %% Classification of Neck Dissection

    Root["Neck Dissection"] --> Criteria{"Classification Criteria"}

    Criteria -->|"Extent: Nodal Levels I–V"| Structures{"Non-lymphatic structures<br/>(SAN, IJV, SCM)"}
    
    Structures -->|"Sacrifice ALL 3"| RND["Classic Radical (RND)<br/>• Levels I–V cleared<br/>• SAN, IJV, SCM sacrificed"]
    Structures -->|"Preserve ≥1"| MRND["Modified Radical (MRND)<br/>• Levels I–V cleared<br/>• ≥1 structure preserved"]

    Criteria -->|"Extent: Specific Nodal Subsets"| SND["Selective (SND)<br/>• Specific levels cleared<br/>• All non-lymphatic structures preserved"]

    Criteria -->|"Extent: Beyond Classic Limits"| END["Extended Dissection<br/>• Additional nodal levels or<br/>adjacent structures excised"]

    %% Styling
    classDef header fill:#e3f2fd,stroke:#2196f3,stroke-width:2px;
    classDef nodeStyle fill:#f5f5f5,stroke:#616161,stroke-width:1px;
    class Root,Criteria header;
    class RND,MRND,SND,END nodeStyle;
```

### Summary Table of Neck Dissection Types

| Dissection Type                             | Nodal Levels Cleared                                               | Non-Lymphatic Structures Sacrificed                                                               | Key Clinical Indications                                                  |
| :------------------------------------------ | :----------------------------------------------------------------- | :------------------------------------------------------------------------------------------------ | :------------------------------------------------------------------------ |
| **Classic Radical Neck Dissection (RND)**   | Levels I – V                                                       | **All 3:** Spinal Accessory Nerve (SAN), Internal Jugular Vein (IJV), Sternocleidomastoid (SCM).  | Advanced N2/N3 nodal disease, nodal fixation, gross extranodal extension. |
| **Modified Radical Neck Dissection (MRND)** | Levels I – V                                                       | **Preserves $\ge 1$ non-lymphatic structure** (SAN, IJV, SCM).                                    | Mobile nodal disease, well-differentiated tumors.                         |
| **Selective Neck Dissection (SND)**         | Specific nodal subsets (e.g., I-III, II-IV, VI)                    | **None** (SAN, IJV, SCM are all preserved).                                                       | Elective clearance in cN0 or early cN+ disease.                           |
| **Extended Radical Neck Dissection**        | Levels I – V + additional levels (VI, VII) or non-lymphatic organs | RND structures + extra structures (e.g., ECA, vagus nerve, hypoglossal nerve, skin, mastoid tip). | Locally advanced invasive malignancies.                                   |

---
### A. Classical Radical Neck Dissection (RND / Crile’s Operation)
- **Historical Context**: First described by _George Crile_.
- **Definition**: En-bloc removal of all cervical lymph node groups from **Levels I through V**, along with the submandibular salivary gland, tail of parotid gland, and **three vital non-lymphatic structures**(mnemonic SIS):
    1. **Spinal Accessory Nerve (CN XI)**
    2. **Internal Jugular Vein (IJV)**
    3. **Sternocleidomastoid Muscle (SCM)**

---

### B. Modified Radical Neck Dissection (MRND)
Defined as the clearance of lymph node **Levels I through V** with preservation of **one or more non-lymphatic structures**. Categorized according to the **Medina Classification**:
1. **MRND Type I**: **Spinal Accessory Nerve (SAN) is preserved**; IJV and SCM are sacrificed.
2. **MRND Type II**: **SAN and IJV are preserved**; SCM is sacrificed.
3. **MRND Type III (_Functional Neck Dissection / Bocca Operation_)**: **All three non-lymphatic structures (SAN, IJV, SCM) are preserved**.

---
### C. Selective Neck Dissection (SND)
SND involves the removal of specific lymph node levels based on predictable patterns of lymphatic spread from primary tumors, preserving SAN, IJV, and SCM:
- **Supraomohyoid Neck Dissection (SOHND)**: Clears **Levels Ia, Ib, II, and III** (nodes superior to the omohyoid muscle).
    - _Primary Use_: Elective neck dissection for clinically node-negative (cN0) oral cavity carcinoma.
- **Lateral Neck Dissection (Jugular / Anterolateral)**: Clears **Levels II, III, and IV**.
    - _Primary Use_: Laryngeal and pharyngeal carcinomas.
- **Central Neck Dissection (CND)**: Clears **Level VI** (pretracheal, paratracheal, and prelaryngeal/Delphian nodes).
    - _Primary Use_: Thyroid malignancies (e.g., Papillary and Medullary Thyroid Carcinomas).
- **Posterolateral Neck Dissection**: Clears **Levels II, III, IV, V**, plus suboccipital and postauricular nodal basins.
    - _Primary Use_: Cutaneous squamous cell carcinoma or melanoma of the posterior scalp and neck.

---
### D. Extended Radical Neck Dissection
Refers to the resection of additional lymph node groups (e.g., Level VII, retropharyngeal, parapharyngeal) or additional non-lymphatic anatomical structures (e.g., External Carotid Artery, Hypoglossal nerve, Vagus nerve, Mastoid tip, overlying skin) beyond the standard RND scope.

---
## 3. Clinical Indications for Neck Dissection
1. **Therapeutic Neck Dissection**: Indicated in patients with clinically, radiologically, or cytologically proven regional nodal metastases ($\text{cN+}$).
2. **Elective / Prophylactic Neck Dissection**: Performed in clinically node-negative ($\text{cN0}$) patients when the estimated risk of occult micrometastases exceeds **20%** (e.g., T3/T4 oral tongue carcinoma, deep tumor depth of invasion $> 4\text{ mm}$, high histological grade).
3. **Neck Dissection in Occult / Unknown Primary**:
    - Defined as biopsy-proven metastatic Squamous Cell Carcinoma (SCC) in a cervical node without a demonstrable primary tumor despite physical examination, CECT/MRI, PET-CT, panendoscopy, and blind surveillance biopsies (fossa of Rosenmüller, pyriform fossa, base of tongue, tonsils).
    - Managed via **Radical/Modified Radical Neck Dissection** followed by comprehensive radiation therapy.

---
## 4. Surgical Steps & Technical Considerations

>[!Warning] Diagram alert: 
>Surgical workflow of radical neck dissection showing skin incisions subplatysmal flap elevation and nodal clearance
```mermaid
graph TD
    Start["Surgical Workflow: Radical Neck Dissection (RND)"] --> A["1. Patient Positioning & Setup"]

    A --> A1["Supine Position with Shoulder Roll (Neck Extension)"]
    A --> A2["15–20° Head-Up Tilt (Reverse Trendelenburg)"]
    A1 ~~~ A2

    A1 --> B["2. Skin Incision Selection"]

    B --> B1["MacFee Incision (Two Parallel Horizontal Creases)"]
    B --> B2["Modified Schobinger Incision (Triradiate Flap)"]
    B --> B3["Crile / Fischel T-Incision"]
    B1 ~~~ B2
    B2 ~~~ B3

    B1 --> C["3. Subplatysmal Flap Elevation"]

    C --> C1["Elevate Skin & Platysma in Subplatysmal Plane"]
    C --> C2["Identify & Protect Marginal Mandibular Branch of Facial Nerve"]
    C1 ~~~ C2

    C1 --> D["4. En-Bloc Nodal & Structural Clearance"]

    D --> D1["Clear Nodal Levels I, II, III, IV & V"]
    D --> D2["Resect Submandibular Gland & Tail of Parotid"]
    D --> D3["Sacrifice Sternocleidomastoid Muscle (SCM)"]
    D --> D4["Sacrifice Internal Jugular Vein (IJV)"]
    D --> D5["Sacrifice Spinal Accessory Nerve (SAN / CN XI)"]
    D1 ~~~ D2
    D2 ~~~ D3
    D3 ~~~ D4
    D4 ~~~ D5

    D1 --> E["5. Closure & Postoperative Management"]

    E --> E1["Meticulous Hemostasis & Saline Irrigation"]
    E --> E2["Protect Carotid Artery (e.g., Levator Scapulae Flap)"]
    E --> E3["Insert Closed Suction Drain (Romovac Drain)"]
    E --> E4["Layered Closure of Subplatysmal Flaps & Skin"]
    E1 ~~~ E2
    E2 ~~~ E3
    E3 ~~~ E4
```
### A. Surgical Incisions
Choice of incision depends on the required exposure, previous radiation history, and flap cosmesis:
- **MacFee Incision**: Two parallel horizontal skin-crease incisions (one submandibular and one supraclavicular). Offers excellent cosmetic outcomes and minimizes skin flap necrosis.
- **Modified Schobinger’s Incision**: A vertical triradiate incision with a broad base.
- **Hockey Stick Incision** and **Fischel T / Crile’s Incision**.
- **Martin's Incision**: A double-Y incision pattern
![Surgical Incisions in Neck Dissection|961](https://i.pinimg.com/1200x/db/97/e0/db97e0bb227885afe7de818f2b932c8a.jpg)
---

### B. Operative Workflow
1. **Patient Positioning**: Supine position with the neck hyperextended (shoulder roll) and rotated to the contralateral side (_Rose position_) with 15–20° head-up tilt to minimize venous congestion.
2. **Flap Elevation**: Skin, subcutaneous fat, and platysma are incised and elevated together in the **subplatysmal plane**.
3. **Nerve Protection**: The **Marginal Mandibular Branch of the Facial Nerve** is protected by elevating the subplatysmal flap beneath the deep fascia or placing horizontal incisions at least **two fingerbreadths below the lower border of the mandible**.
4. **En-Bloc Resection**: Dissection proceeds sequentially along anatomical boundaries to remove the fibrofatty lymph node packet en-bloc.
5. **Drainage**: Closed suction drainage (e.g., **Romovac drain**) is placed prior to layered closure to prevent seroma or hematoma accumulation.

---

## 5. Postoperative Complications

>[!Warning] Diagram alert: 
>Anatomical locations of nerve and vascular injuries during neck dissection
### Nerve Injuries & Clinical Features

|Injured Nerve|Functional Motor/Sensory Deficit|Clinical Presentation|
|:--|:--|:--|
|**Spinal Accessory Nerve (CN XI)**|Paralysis of the Trapezius muscle.|Shoulder drooping, inability to shrug shoulder, winged scapula, severe shoulder pain ("frozen shoulder").|
|**Marginal Mandibular Nerve**|Paralysis of Depressor Anguli Oris.|Drooping of the angle of the mouth, asymmetry when smiling.|
|**Hypoglossal Nerve (CN XII)**|Paralysis of intrinsic and extrinsic tongue muscles.|Tongue deviates **towards the side of the lesion** upon protrusion.|
|**Phrenic Nerve**|Paralysis of the ipsilateral diaphragm.|Hemidiaphragmatic elevation, dyspnea.|
|**Cervical Sympathetic Trunk**|Loss of sympathetic innervation to head/neck.|**Horner's Syndrome**: Ptosis, miosis, anhidrosis, enophthalmos.|

---

### Vascular & Systemic Complications
1. **Carotid Blowout Syndrome**:
    - Catastrophic rupture of the Internal or Common Carotid Artery.
    - Precipitated by wound infection, salivary fistula, skin flap necrosis, or previous radiotherapy.
    - _Prevention_: Prophylactic coverage of the carotid artery using a **Levator Scapulae muscle flap** or dermal graft.
2. **Chyle Leak (Chylous Fistula)**:
    - Occurs due to intraoperative injury to the **Thoracic Duct** (most common during Level IV clearance on the left side).
    - Manifests as milky, turbid fluid accumulation in the suction drain.
3. **Elevated Intracranial Pressure (ICP) & Cerebral Edema**:
    - Ligation of **one Internal Jugular Vein** causes a 3-fold rise in ICP, while **simultaneous bilateral IJV ligation** leads to a **5-fold rise in ICP** due to severe impairment of venous return.
    - _Clinical Management_: Position the patient head-up, administer osmotic diuretics (Mannitol), avoid tight pressure dressings, and stagger bilateral neck dissections by 3–6 weeks when possible.

---

## 6. Special Procedures & Related Concepts

### A. Commando Operation (Composite Resection)
- **Definition**: En-bloc composite resection consisting of:
    1. Wide local excision of the primary oral cavity tumor.
    2. Hemimandibulectomy.
    3. Ipsilateral Radical Neck Dissection.
- **Indications**: Locally advanced oral cavity cancers (e.g., retromolar trigone, alveolus, floor of mouth) with direct mandibular invasion and regional nodal metastases.

---

### B. Sentinel Lymph Node Biopsy (SLNB)
- **Concept**: Identifies the **sentinel lymph node**—the first-echelon draining lymph node in the regional lymphatic basin.
- **Technique**:
    - Dual-tracer technique: Peritumoral/subdermal injection of **Technetium-99m sulfur colloid** (detected via hand-held gamma probe) and **isosulfan or methylene blue dye** (visualized intraoperatively).
    - If the biopsy-harvested sentinel node is negative for metastasis on histopathology/immunohistochemistry, formal neck dissection is safely omitted, sparing morbidity.
---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
