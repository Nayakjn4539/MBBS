---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 759
---

# Testicular Torsion

### Definition and Pathogenesis

Testicular torsion is a critical urological emergency characterized by the twisting of the spermatic cord, which rapidly obstructs the venous drainage of the testis. 

Because the thin-walled veins are compressed first while the thick-walled arteries remain patent, blood continues to enter the testis but cannot escape. This isolated venous occlusion leads to intense vascular engorgement, severe swelling, and increased interstitial pressure. As the pressure rapidly rises within the unyielding tunica albuginea, arterial inflow is eventually choked off, resulting in acute ischaemia and subsequent haemorrhagic infarction (also known as a red infarct) of the testicular parenchyma.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of testicular torsion: Twisting of spermatic cord -> Venous occlusion -> Severe congestion and edema -> Arterial occlusion -> Ischemia -> Hemorrhagic (red) infarction

### Anatomical and Clinical Variants

There are two primary variants of testicular torsion, classified by their anatomical location and typical age of onset:

| Feature | Neonatal Torsion (Extravaginal) | Adult Torsion (Intravaginal) |
| :--- | :--- | :--- |
| **Age Group** | In utero or shortly after birth | Adolescence and young adults |
| **Pathoanatomy** | The entire testis, epididymis, and tunica vaginalis twist together within the scrotum. | The testis rotates freely *within* the tunica vaginalis. |
| **Predisposing Defect** | Poor fixation of the gubernaculum testis to the scrotal wall. | Associated with the bell clapper deformity (high attachment of the tunica vaginalis to the spermatic cord). |
| **Laterality** | Can be bilateral, but often presents as a unilateral firm, painless scrotal mass. | Usually unilateral. The underlying bell clapper deformity is typically bilateral. |

> [!warning] Diagram Alert
> Illustration comparing normal testicular anatomy, extravaginal torsion (neonatal), and intravaginal torsion with the bell clapper deformity

### Clinical Features

*   **Sudden onset of severe pain:** Acute, agonizing testicular pain that may radiate to the lower abdomen or groin.
*   **Absent reflex:** Loss of the cremasteric reflex on the affected side is a highly sensitive clinical sign.
*   **Physical Exam:** The affected testis is typically high-riding and lies transversely within the scrotum due to the shortened, twisted spermatic cord.
*   **Transillumination:** The swollen scrotum does *not* transilluminate (which clinically differentiates it from a [[hydrocele]]).
*   **Systemic signs:** Frequently accompanied by nausea and vomiting.

### Morphology

#### Gross Appearance
*   The affected testis becomes markedly enlarged, swollen, and tense.
*   The tissue takes on a dark red-to-purple discoloration due to the massive accumulation of deoxygenated blood and haemorrhagic infarction.
*   If necrosis is advanced, the testicular parenchyma appears soft, friable, and frankly necrotic.

#### Microscopic Features
*   **Early stage:** Massive interstitial [[haemorrhage]] and extreme vascular congestion.
*   **Late stage:** Diffuse coagulative necrosis of the seminiferous tubules and the interstitial [[Leydig cells]].
*   There is an eventual infiltration of [[Leukocyte Classification#Neutrophils|neutrophils]] at the margins as an inflammatory response to the necrotic tissue.

### Mnemonic for Quick Recall

To remember the key features of Testicular Torsion, use the mnemonic **TORSION**:
*   **T** - **T**wisting of the spermatic cord
*   **O** - **O**cclusion of veins occurs first (leads to red infarct)
*   **R** - **R**eflex (cremasteric) is absent
*   **S** - **S**udden, severe scrotal pain
*   **I** - **I**ntravaginal type is associated with the bell clapper deformity
*   **O** - **O**rchiopexy (bilateral) is the required surgical treatment
*   **N** - **N**ecrosis (coagulative necrosis) occurs within 6 hours if untreated

### Pathological Consequences & Management Note
Prolonged ischaemia (typically greater than 6 hours) leads to irreversible coagulative necrosis and complete loss of testicular viability. Immediate surgical detorsion is required. If the testis is already necrotic, an orchiectomy is performed. Because the bell clapper deformity is usually bilateral, a prophylactic orchiopexy (surgical fixation) of the contralateral healthy testis to the scrotal wall is always performed to prevent future episodes.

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
