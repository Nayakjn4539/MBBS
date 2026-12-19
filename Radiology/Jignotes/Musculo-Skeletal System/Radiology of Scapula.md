---
status: pending
tags: []
subject: Radiology
topic: Musculo-Skeletal System
up: 173
---
# Radiology of Scapula

# Radiographic Anatomy and Normal Variants of the Scapula

Understanding the normal radiographic appearance of the scapula is crucial, as overlapping shadows can frequently mimic pathology in the chest and shoulder.

*   **Pseudolesions on Chest Radiographs:** On a lateral chest radiograph, the inferior angle of the scapula overlies the lung fields and can closely simulate a solitary lung mass. Furthermore, on a posterior-anterior (PA) chest film, the spine of the scapula casts a distinct linear shadow that may initially be mistaken for pleural thickening or a pleural line. 
*   **The Trans-Scapular View (Y-View):** The scapula possesses a prominent bony ridge, the scapular spine, running along its posterior aspect. On a lateral (trans-scapular) radiograph, the anatomic arrangement of the scapular body, the acromion, and the coracoid process normally creates the classic **Mercedes Benz sign**. In a normal, undislocated shoulder, the round humeral head is perfectly centered within the convergence of this sign.

# Congenital Anomalies

## Sprengel's Deformity
Sprengel's deformity is the most common congenital anomaly of the shoulder, characterized by an abnormally high and dysplastic scapula.

*   **Embryology:** The deformity arises from a failure of the shoulder girdle to descend from its embryonic position in the cervical region down to the upper thorax, a process that is normally completed by the end of the third fetal month.
*   **Radiographic Features:** 
    *   The condition is usually unilateral, though bilateral cases can occur.
    *   The scapula is elevated, and its shape is altered, frequently appearing shortened along its vertebral border, making it resemble an equilateral triangle. 
    *   The scapula rotates abnormally, typically with the inferior angle rotating medially toward the spine.
*   **The Omovertebral Bone:** An accessory bony, cartilaginous, or fibrous connection called the omovertebral (or suprascapular) bone is frequently present. This structure bridges the superior angle or upper vertebral border of the scapula to the cervical spine and varies greatly in size and radiopacity.

**Mnemonic for Sprengel's Deformity Features:** 
Remember the acronym **SHOULDER**:
*   **S**pina bifida (frequently coexists)
*   **H**igh scapula
*   **O**movertebral bone
*   **U**nilateral (most commonly)
*   **L**imited neck motion (due to Klippel-Feil association)
*   **D**escent failure (arrests before 3rd fetal month)
*   **E**quilateral triangle shape
*   **R**ib anomalies (cervical ribs or absent ribs often coexist)

## Cleidocranial Dysplasia
This is a skeletal dysplasia heavily impacting membranous bone formation.
*   **Scapular Findings:** The scapulae are typically small and deformed. 
*   **Associated Findings:** It is classically accompanied by partial or complete aplasia/hypoplasia of the clavicles (predominantly the lateral two-thirds), delayed closure of skull sutures, wormian bones, and delayed ossification of the pubic bones.

# Scapular Trauma and Fractures

Scapular fractures are relatively uncommon, comprising only about 1% of all bodily fractures. Because the scapula is heavily protected by thick musculature, fracturing it requires a tremendous amount of force.

*   **Associated Injuries:** The presence of a scapular fracture implies major blunt trauma. Therefore, these fractures are highly associated with other severe bony and intrathoracic injuries, including rib fractures, clavicular fractures, pneumothorax, and pulmonary contusions. 
*   **Diagnostic Modalities:** Scapular fractures are frequently missed on initial plain radiographs, especially in the multitrauma setting where patient positioning is suboptimal. While special oblique views can help, Computed Tomography (CT) is the definitive method of choice for evaluating the scapula whenever clinical suspicion of a fracture exists or when plain films are inadequate.

| Fracture Location | Mechanism & Clinical Associations |
| --- | --- |
| **Body of Scapula** | Accounts for 50-70% of all scapular fractures.<br>Results from direct, high-energy impact.<br>Often associated with rib fractures and underlying lung injury. |
| **Glenoid Rim** | Occurs in approximately 20% of shoulder dislocations.<br>Most commonly an anterior rim fracture accompanying anterior glenohumeral dislocation. |
| **Coracoid Process** | Can occur secondary to an anterior humeral dislocation.<br>May also present as an avulsion fracture due to massive traction by the coracoclavicular ligaments or the coracobrachialis muscle.<br>Classically seen in "shotgun or rifle recoil" injuries against the anterior shoulder. |

# Glenohumeral Dislocations and Scapular Lesions

The scapula's glenoid fossa provides the shallow articular surface for the humeral head. Glenohumeral joint dislocations frequently damage the scapular labrum and bone.

*   **Anterior Dislocation:** The most common form of dislocation (90-95% of cases). The humeral head lies medial and inferior to the glenoid fossa. 
*   **Bankart Lesion:** As the humeral head displaces anteriorly, it often strips or avulses the inferior glenoid labrum from the anterior scapula, known as a Bankart lesion.
*   **Posterior Dislocation:** Less common, often following seizures or severe electric shocks. The humeral head is displaced posterior to the glenoid. On the trans-scapular Y-view, the normal Mercedes Benz sign is disrupted, confirming the posterior location of the humeral head relative to the glenoid intersection. 

# Scapular Tumors and Neoplasms

While primary bone tumors of the scapula are rare, the scapula is considered a "flat bone" and is subject to specific neoplastic rules.

*   **Benign Tumors:** Osteochondromas frequently arise from flat bones like the pelvis and scapula. Unlike the pedunculated variants found in long bones, osteochondromas in the scapula are almost invariably sessile (broad-based). 
*   **Malignant Transformation:** Cartilage-forming tumors in the flat bones (including the scapula and pelvis) carry a significantly higher potential danger of malignant transformation into chondrosarcoma compared to similar lesions in the small bones of the hands and feet. Any new pain, growth, or radiographic ill-definition in a scapular cartilage lesion must be treated with high suspicion for malignancy.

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
