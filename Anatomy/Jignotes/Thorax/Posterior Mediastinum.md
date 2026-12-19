---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 458
---

# Posterior Mediastinum

The posterior mediastinum is a relatively long, narrow space located in the posterior part of the [[inferior mediastinum]]. It serves as a major conduit for structures passing between the thorax and the abdominal cavity. 

> [!warning] Diagram Alert
> cross-section of the thorax at the level of T8 showing the boundaries and contents of the posterior mediastinum

#### Boundaries
The anatomical limits of the posterior mediastinum are well-defined by surrounding musculoskeletal and visceral structures:

| Boundary | Associated Structures |
| :--- | :--- |
| **Anteriorly** | [[Fibrous pericardium]], bifurcation of [[trachea]], pulmonary vessels, and the posterior part of the upper surface of the respiratory diaphragm. |
| **Posteriorly** | Lower eight [[thoracic vertebrae]] (T5 to T12), intervening intervertebral discs, and the anterior longitudinal ligament. |
| **Superiorly** | An imaginary transverse plane passing through the sternal angle in front and the lower border of the T4 vertebral body behind (separates it from the [[superior mediastinum]]). |
| **Inferiorly** | Respiratory diaphragm. |
| **Laterally (Each side)** | Mediastinal pleura. |

#### Contents
The contents of the posterior mediastinum consist of vital longitudinal structures tracking along the posterior thoracic wall. 

**Mnemonic to remember the contents:** **DATES**
*   **D**escending thoracic aorta
*   **A**zygos venous system
*   **T**horacic duct
*   **E**sophagus
*   **S**planchnic nerves (and [[sympathetic trunk]])

**1. Gastrointestinal Tract**
*   **[[Oesophagus]]:** Descends through the posterior mediastinum lying directly posterior to the [[pericardium]] and anterior to the thoracic vertebrae. It is accompanied by the anterior and posterior vagal trunks.

**2. Arterial System**
*   **Descending thoracic aorta:** A continuation of the [[arch of aorta]], it lies to the left of the vertebral column superiorly and approaches the midline inferiorly, passing through the aortic hiatus of the [[diaphragm]] at the T12 level.
*   **Branches:** Gives off [[posterior intercostal arteries]], esophageal branches, [[bronchial arteries]], and mediastinal branches.

**3. Venous System**
*   **[[Azygos vein]]:** Ascends on the right side of the vertebral column, arching anteriorly above the right main bronchus to join the [[superior vena cava]].
*   **[[Hemiazygos vein]] & [[Accessory hemiazygos vein]]:** Ascend on the left side and cross the midline (usually at T8 and T9 respectively) to drain into the azygos vein.

**4. Lymphatic System**
*   **[[Thoracic duct]]:** The largest lymphatic vessel in the body. It enters the posterior mediastinum through the aortic hiatus, ascends between the descending thoracic aorta (left) and azygos vein (right), and crosses to the left side of the oesophagus at the level of the T5 vertebra.
*   **Posterior mediastinal lymph nodes:** Situated alongside the [[aorta]] and oesophagus, draining the posterior pericardium, diaphragm, and oesophagus.

**5. Nervous System**
*   **Vagus nerves (Cranial Nerve X):** Descend posterior to the lung roots. The right and left vagi form the [[oesophageal plexus]] around the oesophagus and eventually organize into anterior and posterior vagal trunks.
*   **[[Thoracic sympathetic trunk]]:** Runs along the lateral margins of the thoracic vertebrae.
*   **Splanchnic nerves:** The greater splanchnic nerve, lesser splanchnic nerve, and least splanchnic nerve arise from the lower eight thoracic sympathetic ganglia and descend to supply abdominal viscera.

---

#### Applied & Clinical Anatomy

*   **Mediastinal Syndrome:** Compression of the mediastinal structures by masses (e.g., bronchogenic carcinoma, Hodgkin's disease causing enlarged mediastinal lymph nodes, or aortic aneurysm) leads to a constellation of symptoms:
    *   **[[Dysphagia]]**: Difficulty swallowing due to pressure on the oesophagus.
    *   **Dyspnoea**: Difficulty breathing and cough from pressure on the trachea or main bronchi.
    *   **Dysphonia**: Hoarseness of voice from compression of the left recurrent laryngeal nerve.
    *   **Intercostal neuralgia**: Pain radiating along the ribs due to compression of intercostal nerves.
    *   Erosion of vertebral bodies causing severe back pain.
*   **Hiatus Hernia:** The esophageal hiatus in the diaphragm may be lax, allowing the [[stomach]] to herniate superiorly into the posterior mediastinum. This produces symptoms of acid reflux, mucosal ulceration, and bleeding.
*   **Aortic Dissection/Aneurysm:** Dilation or dissection of the descending thoracic aorta can cause intense, tearing back pain. Pain impulses are transmitted via sympathetic nerves from the aortic wall to the spinal cord.
*   **Cold Abscess:** Infection (such as tuberculosis of the thoracic vertebrae, known as Pott's disease) can track down the posterior mediastinum along the prevertebral fascia, presenting as a mass or tracking further downwards into the psoas muscle sheath.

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
