---
status: pending
tags: []
subject: Pharmacology
topic: Prostaglandins
up: 146
---

# Indications of Prostaglandins

Prostaglandins are potent lipid autacoids derived from [[arachidonic acid]] that mediate diverse physiological and pathological functions. Various synthetic prostaglandin analogs are utilized in clinical practice across multiple medical specialties.

> [!warning] Diagram Alert
> Flowchart illustrating the synthesis of prostaglandins from arachidonic acid via the cyclooxygenase pathway and mapping each specific prostaglandin analogue to its target organ system and clinical indications

#### 1. Obstetrics and Gynaecology
Prostaglandin analogs play a critical role in obstetric practice due to their ability to induce myometrial contraction and cause cervical changes.
*   **Cervical Ripening and Induction of Labour:** Dinoprostone (a synthetic PGE2 analog) is applied locally (vaginal insert or gel) to promote cervical ripening and stimulate uterine contractions for the induction of labour.
*   **Medical Abortion:** [[Misoprostol]] (a PGE1 analog) is widely used, often in combination with [[Corticosteroid Antagonists#Mifepristone|Mifepristone]] (an antiprogestin), for the termination of pregnancy.
*   **[[Postpartum Hemorrhage]] (PPH):** Carboprost (a PGF2alpha analog) is a potent uterotonic agent administered to control refractory postpartum hemorrhage.

#### 2. Gastroenterology
Endogenous prostaglandins (especially PGE2 and PGI2) protect the gastric mucosa by stimulating mucus secretion and bicarbonate secretion, while simultaneously inhibiting gastric acid secretion and enhancing mucosal blood flow.
*   **Prevention of NSAID-induced Peptic Ulcers:** Nonsteroidal anti-inflammatory drugs (NSAIDs) inhibit cyclooxygenase enzymes, depleting endogenous prostaglandins and leading to [[peptic ulcer disease]]. Misoprostol is administered orally to replace these deficient prostaglandins, effectively preventing and treating NSAID-induced ulcers.

#### 3. Ophthalmology
*   **Open-Angle Glaucoma:** Topical PGF2alpha analogs such as Latanoprost, Bimatoprost, and Travoprost are first-line agents for [[glaucoma]]. They lower intraocular pressure by increasing the uveoscleral outflow of [[aqueous humor]]. 

#### 4. Cardiovascular System
*   **[[Patent Ductus Arteriosus]] (PDA):** Intravenous Alprostadil (a PGE1 analog) is crucial in neonates with certain ductus-dependent congenital heart defects. It prevents the closure of the ductus arteriosus, maintaining systemic or pulmonary oxygenation until corrective surgery can be performed.
*   **[[Pulmonary Arterial Hypertension]] (PAH):** PGI2 analogs (such as Epoprostenol and Iloprost) act as powerful pulmonary vasodilators. They are administered (intravenously or via inhalation) to reduce pulmonary vascular resistance and improve symptoms in severe [[pulmonary hypertension]].

#### 5. Urology and Andrology
*   **[[Erectile Dysfunction]]:** Alprostadil (PGE1) relaxes the trabecular smooth muscle and dilates the cavernosal arteries. It can be administered via intracavernosal injection or as a transurethral suppository to produce an erection. 

#### 6. Hematology and Miscellaneous
*   **Platelet Aggregation Inhibition:** Epoprostenol (synthetic [[prostacyclin]]/PGI2) strongly inhibits platelet aggregation. It is used to prevent inappropriate [[thrombosis]] in settings such as meningococcal sepsis or to maintain circuit patency during hemodialysis.

### Summary Table of Prostaglandin Analogues

| Prostaglandin Class | Drug Name | Primary Clinical Indications |
| :--- | :--- | :--- |
| **PGE1 Analogs** | Misoprostol | NSAID-induced peptic ulcers, Medical abortion |
| | Alprostadil | Erectile dysfunction, Maintenance of Patent ductus arteriosus |
| **PGE2 Analogs** | Dinoprostone | Cervical ripening, Induction of labour |
| **PGF2alpha Analogs** | Carboprost | Postpartum hemorrhage |
| | Latanoprost, Bimatoprost | Open-angle glaucoma |
| **PGI2 Analogs (Prostacyclin)** | Epoprostenol, Iloprost | Pulmonary arterial hypertension, Inhibition of platelet aggregation |

### 🧠 Mnemonic to remember Prostaglandin Indications

To easily recall the major uses, remember: **"A PDA GIVES"**

*   **A** - **A**bortion (Misoprostol)
*   **P** - **P**atent Ductus Arteriosus (Alprostadil)
*   **D** - **D**elivery induction (Dinoprostone)
*   **A** - **A**cid secretion inhibition for ulcers (Misoprostol)
*   **G** - **G**laucoma (Latanoprost, Bimatoprost)
*   **I** - **I**mpotence / Erectile Dysfunction (Alprostadil)
*   **V** - **V**ascular pulmonary hypertension (Epoprostenol)
*   **E** - **E**xtreme bleeding / PPH (Carboprost)
*   **S** - **S**epsis platelet inhibition (Epoprostenol)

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
