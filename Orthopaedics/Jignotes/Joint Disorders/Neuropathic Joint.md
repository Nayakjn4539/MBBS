---
status: pending
tags: []
subject: Orthopaedics
topic: Joint Disorders
up: 165
---


# Neuropathic Joint (Charcot's Joint)

### Definition
A **Neuropathic Joint**, also known as **Charcot's Joint**, is a progressive degenerative and destructive joint disorder secondary to abnormal pain sensation and proprioception (position sense). It is characterized by joint destruction and disorganization that is out of proportion to the patient's symptoms (specifically pain).

### Etiology
The condition arises due to underlying neurological disorders that impair deep sensation.

**Common Causes:**
*   **[[Diabetes Mellitus]]**: Most common cause in developed countries (causes Diabetic Neuropathy).
*   **[[Syringomyelia]]**: Fluid-filled cyst (syrinx) in the spinal cord.
*   **[[Tabes Dorsalis]]**: A late manifestation of [[Neurosyphilis]].
*   **[[Leprosy]]** (Hansen's Disease): Common cause in developing countries.
*   **[[Neural Tube defects|Spina Bifida]]** (Meningomyelocele).
*   **Peripheral Nerve Lesions**: Traumatic division of nerves (e.g., Sciatic Nerve).
*   **Congenital Indifference to Pain** (Hereditary Sensory Neuropathy).
*   **Intra-articular Steroids**: Repeated injections.

**Table: Specific Associations of Etiology and Joint Involvement**

| Underlying Condition | Common Joints Affected |
| :--- | :--- |
| **Tabes Dorsalis** | Knee, Hip, Ankle, Spine (Lumbar) |
| **Syringomyelia** | **Upper Limb Joints**: Shoulder, Elbow, Wrist |
| **Diabetes Mellitus** | **Foot and Ankle** (Midfoot, Hindfoot) |
| **Leprosy** | Hands and Feet (Small joints) |
| **Spina Bifida** | Foot and Ankle |

### Pathogenesis
The pathological process is initiated by an injury or repetitive microtrauma in a joint that lacks protective sensation.

1.  **Destructive (Atrophic) Phase**:
    *   Loss of protective sensation allows repetitive trauma to go unnoticed.
    *   Trauma triggers an inflammatory response $\rightarrow$ Hyperemia (increased blood flow).
    *   Hyperemia causes osteoclastic bone resorption (washout of bone calcium).
    *   The joint becomes unstable and susceptible to further damage.

2.  **Hypertrophic (Proliferative/Repair) Phase**:
    *   If the joint is protected, repair attempts occur.
    *   Massive formation of **Callus** and **Osteophytes**.
    *   Sclerosis of bone ends.
    *   Calcification in surrounding soft tissues (heterotopic ossification).
    *   Loose bodies form within the joint.

> **Clinical Implication:** The process is a vicious cycle. The lack of pain allows continued use of the damaged joint, leading to rapid and severe disintegration.

### Clinical Features
*   **Onset**: usually insidious, often following minor trauma.
*   **Swelling**: The joint is grossly swollen due to **[[Effusion]]** or **Hemarthrosis**.
*   **Pain**: Surprisingly **painless** or the pain is disproportionately mild compared to the gross destruction visible. (Note: It is not always completely anesthetic; some discomfort may be present).
*   **Instability**: Exaggerated range of movement and pathological mobility due to ligament laxity and bone destruction.
*   **Deformity**: Gross deformity due to joint subluxation or dislocation.
*   **Crepitus**: A coarse grating sensation is felt on movement, often described as a **"Bag of Bones"**.
*   **Examination**:
    *   Joint feels "boggy" and thickened.
    *   In the acute phase, signs of inflammation (warmth, redness) may mimic infection.
    *   **Neurological Exam**: Reveals underlying deficits (e.g., loss of deep tendon reflexes in Tabes Dorsalis, dissociated sensory loss in Syringomyelia).

> [!warning] Diagram Alert
> Clinical photo of a swollen, deformed knee with valgus/varus deformity characteristic of Charcot's joint

### Radiological Features (X-ray)
The radiographic appearance is often dramatic and diagnostic. The features can be summarized by the **6 D's**.

**The 6 D's of Neuropathic Joint:**
1.  **D**istension (Joint effusion)
2.  **D**isorganization (of the joint anatomy)
3.  **D**islocation (or subluxation)
4.  **D**ebris (Loose bodies/bony fragments within the joint)
5.  **D**ensity (Sclerosis/increased bone density)
6.  **D**estruction (of articular surfaces)

*   **Atrophic Type**: Characterized by bone resorption, disappearing bone ends (e.g., "Licked candy stick" appearance), and pencil-in-cup deformities. Common in the upper limb.
*   **Hypertrophic Type**: Characterized by massive osteophytes, sclerosis, and large loose bodies. Common in weight-bearing joints (Knee, Hip).

> [!warning] Diagram Alert
> X-ray of a Charcot's knee showing massive destruction, debris, and disorganization

### Differential Diagnosis
1.  **[[Osteoarthritis]]**: Pain is usually severe; destruction is less rapid.
2.  **[[Septic Arthritis]]**: Presents with fever, severe pain, and systemic toxicity (Charcot joint is usually afebrile and painless).
3.  **Tumors**: Skeletal metastasis or primary bone tumors.
4.  **[[Tuberculosis]]** of the joint.

### Management
Management is difficult and primarily conservative. The goal is to halt destruction and maintain function.

#### 1. Conservative Management (Mainstay)
*   **Prevention**: Meticulous care of insensitive limbs (especially diabetic feet) to avoid trauma.
*   **Protection**:
    *   Rest and non-weight bearing during the acute (inflammatory) phase.
    *   **Immobilization**: Use of total contact casts or splints to allow inflammation to subside.
*   **Support**:
    *   **Orthosis**: Calipers (e.g., weight-relieving caliper for the knee), braces, or molded shoes to stabilize the joint and prevent further deformity.
*   **Medications**: Bisphosphonates may help reduce bone turnover during the active phase.

#### 2. Surgical Management
Surgery is generally **discouraged** due to high complication rates (infection, non-union, implant failure).

*   **[[Arthrodesis]] (Fusion)**:
    *   Difficult to achieve bony union.
    *   Compression arthrodesis (e.g., Charnley's clamp) may be attempted for the knee if the joint is grossly unstable and bracing fails.
    *   High risk of non-union or failure of fixation.
*   **Arthroplasty (Joint Replacement)**:
    *   **Contraindicated** in most cases.
    *   The prosthesis loosens rapidly due to poor bone stock and lack of protective sensation.
*   **[[Amputation]]**:
    *   Indicated as a salvage procedure for severe instability, uncontrollable infection, or gross deformity making the limb non-functional.

> **Clinical Implication:** Never perform a total knee replacement (TKR) on a Charcot knee; it is destined to fail due to ligamentous instability and bone destruction.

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
