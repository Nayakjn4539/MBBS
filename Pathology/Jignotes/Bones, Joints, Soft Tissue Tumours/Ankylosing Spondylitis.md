---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 973
---

# Ankylosing Spondylitis

*(Note: The detailed pathological, morphological, and clinical features provided below—apart from the HLA-B27 association—are incorporated from outside of the given sources to ensure a comprehensive, exam-ready answer. You may want to independently verify this external information.)*

#### 1. Genetics and Immunology (Source-Supported)
*   **Genetic Link:** Ankylosing spondylitis is strongly associated with specific human leukocyte antigens(HLA). 
*   **Specific Allele:** There is a prominent and highly specific association with the **[[Ankylosing Spondylitis|HLA-B27]]** allele, which is a **Class I MHC molecule**.
*   **Diagnostic Utility:** Because of this strong genetic correlation, HLA antigen typing via serological or molecular methods serves as a critical diagnostic and screening tool for recognizing this autoimmune disorder.

#### 2. Definition and Overview
*   **Definition:** A chronic, progressive inflammatory disease of the axial skeleton and large peripheral joints.
*   **Primary Sites:** It characteristically involves the sacroiliac joints (causing sacroiliitis) and the vertebral column (causing spondylitis), eventually leading to progressive bony fusion (ankylosis).

#### 3. Pathogenesis
*   **Immune Response:** Triggered by an environmental factor (often an enteric infection or genitourinary infection) in a genetically susceptible host.
*   **Molecular Mimicry:** Cross-reactivity between bacterial antigens (such as *Klebsiella*) and HLA-B27 triggers a CD8+ T-cell mediated immune response.
*   **Target Tissue:** The primary target of the immune attack is the enthesis (the site where tendons and ligaments insert into the bone).

#### 4. Pathology and Morphology
> [!warning] Diagram Alert
> Flowchart and anatomical drawing showing the progression from initial sacroiliitis and enthesitis to the formation of syndesmophytes, culminating in a fused bamboo spine

*   **Enthesitis**: The primary and earliest lesion is inflammation at the enthesis, accompanied by localized osteitis and granulation tissue formation.
*   **Synovitis**: Chronic inflammation of the synovial membrane similar to [[Pathology/Jignotes/Bones, Joints, Soft Tissue Tumours/Rheumatoid Arthritis]], but without the formation of rheumatoid nodules.
*   **Cartilage Destruction**: The expanding pannus erodes the articular cartilage and the underlying subchondral bone.
*   **Bony Ankylosis**: The destroyed joint space is replaced by fibrocartilage, which subsequently undergoes ossification, leading to rigid joint fusion.
*   **Syndesmophytes**: Bony bridges form between adjacent vertebrae across the outer margins of the intervertebral discs.
*   **Bamboo Spine**: The continuous, vertical ossification of the anterior longitudinal ligament and fusion of the vertebrae gives the spine a rigid, bamboo-like appearance on radiographs.

#### 5. Clinical Features
*   **Demographics:** Typically presents in young males (second or third decade of life).
*   **Inflammatory Back Pain**: Insidious onset of dull lower back pain that characteristically *worsens* with rest and *improves* with exercise.
*   **Morning Stiffness**: Significant stiffness upon awakening, lasting >30 minutes.
*   **Loss of Mobility:** Progressive restriction of spinal movements in all planes (assessed clinically via Schober's test).
*   **Postural Changes:** Loss of lumbar lordosis and an exaggerated thoracic kyphosis, eventually resulting in a stooped posture.

#### 6. Extra-articular Manifestations
Because ankylosing spondylitis is a systemic disorder, it affects multiple organ systems outside of the musculoskeletal system:

| Organ System | Associated Pathology |
| :--- | :--- |
| **Ocular** | Acute anterior uveitis (most common extra-articular feature, presenting with a painful, red eye) |
| **Cardiovascular** | Aortitis (leading to [[aortic regurgitation]]), cardiac conduction defects |
| **Respiratory** | Apical pulmonary fibrosis, restrictive lung disease (due to fusion of the rib cage restricting chest expansion) |
| **Gastrointestinal** | Asymptomatic mucosal inflammation, clinical [[inflammatory bowel disease]] |

#### 7. Mnemonic for Quick Recall
**Mnemonic to remember the core features of Ankylosing Spondylitis: "BAMBOO"**
*   **B** - **B27 HLA** association
*   **A** - **Aortitis** / **[[Anterior uveitis]]**
*   **M** - **Morning stiffness** (which improves with physical activity)
*   **B** - **Bamboo spine** (classic radiographic finding)
*   **O** - **Ossification** of spinal ligaments (forming syndesmophytes)
*   **O** - **Oligoarthritis** (often involves large peripheral joints asymmetrically)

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
