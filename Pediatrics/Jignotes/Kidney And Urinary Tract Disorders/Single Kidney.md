---
status: pending
tags: []
subject: Pediatrics
topic: Kidney And Urinary Tract Disorders
up: 378
---
# Single Kidney (Renal Agenesis)
#### **Overview and Etiopathogenesis**
A single kidney typically refers to unilateral renal agenesis, a condition where one kidney fails to develop while the contralateral kidney remains normal in size, position, and function. 
*   **Pathogenesis**: The agenesis occurs due to the primary failure in the formation of the ureteric bud or its inability to engage and interact properly with the renal mesenchyme during embryological development. 
*   **Physiological Response**: The remaining solitary kidney undergoes compensatory hypertrophy in post-natal life to maintain adequate glomerular function.

---
#### **Unilateral Renal Agenesis**
**Clinical Features and Associations**
*   **Presentation**: Usually completely asymptomatic and is most commonly detected incidentally on prenatal or postnatal [[ultrasonography]].
*   **Associated Renal Anomalies**: The condition may be associated with other congenital abnormalities, most notably contralateral [[vesicoureteric reflux]] (VUR).
*   **Associated Extra-Renal Syndromes**: It can occur sporadically or as a component of genetic syndromes, including:
    *   Brachio-oto-renal syndrome
    *   [[DiGeorge syndrome]]
    *   [[Aplastic Anemia|Fanconi anemia]]
    *   Fraser renal coloboma syndrome
    *   Williams-Beuren syndrome
*   **Genital Tract Malformations**: In females, mesonephric anomalies are frequently associated. These can manifest as a blind vagina, hemivagina, or hemiuterus.

**Diagnosis and Investigations**
*   **Ultrasonography**: Confirms the diagnosis by demonstrating the absence of renal tissue in the normal renal fossa or any ectopic location.
*   **DMSA scan** (Dimercaptosuccinic acid scan): Indicated to rule out an ectopic kidney and to assess for any renal cortical scarring resulting from associated vesicoureteric reflux.
*   **Pelvic ultrasonography**: Recommended for girls with a single kidney. This is ideally performed after [[thelarche]] and before the onset of [[menarche]] to rule out associated female genital tract abnormalities.

**Management and Follow-Up**
*   **Lifestyle Modifications**: Children should be advised to strictly avoid **contact sports** (e.g., boxing, rugby, martial arts) to prevent direct physical trauma to the solitary functional kidney.
*   **Medical Monitoring**: Although patients maintain normal [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]], the solitary kidney is at risk of hyperfiltration injury over time. They require **annual monitoring** for:
    *   [[Cardiovascular Diseases|Hypertension]]
    *   [[Proteinuria]]

---

#### **Bilateral Renal Agenesis**
**Clinical Features and Pathophysiology**
*   Bilateral renal agenesis is a lethal congenital anomaly. 
*   **Fetal Urine Production**: Fetal urine is a critical component of [[amniotic fluid]] and is essential for normal lung development.
*   **Pathological Cascade**: The absence of both kidneys leads to a profound lack of fetal urine, resulting in severe [[oligohydramnios]]. 
*   **Outcome**: Fetuses rarely survive to term. The usual cause of death in neonates is lethal pulmonary hypoplasia secondary to the oligohydramnios.

**[[Agenesis of Kidneys#Potter Sequence|Potter Sequence]] (Potter's Syndrome)**
The physical compression of the fetus due to lack of amniotic fluid leads to characteristic dysmorphic features and limb anomalies at birth. 
*   **Facies**: Low set ears, flat nose, prominent epicanthic folds, and a small chin ([[micrognathia]]).
*   **Limbs**: Positional limb deformities (e.g., Congenital Clubfoot).

> **Mnemonic for Potter Sequence: POTTER**
> **P**ulmonary hypoplasia (Cause of death)
> **O**ligohydramnios (Triggering event)
> **T**wisted face (Potter facies: low set ears, flat nose, small chin)
> **T**wisted extremities (limb anomalies)
> **E**xtra-renal anomalies
> **R**enal agenesis (Bilateral)

> [!warning] Diagram Alert
> Flowchart demonstrating the sequence of events in Potter's syndrome starting from Bilateral Renal Agenesis leading to decreased fetal urine, resulting in Oligohydramnios, which causes both fetal compression (Potter facies, limb anomalies) and Pulmonary Hypoplasia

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
