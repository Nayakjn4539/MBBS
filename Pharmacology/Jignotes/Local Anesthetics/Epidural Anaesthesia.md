---
status: pending
tags: []
subject: Pharmacology
topic: Local Anesthetics
up: 367
---

# Epidural Anaesthesia

Epidural anaesthesia is a widely used regional anaesthesia technique achieved by injecting a local anaesthetic into the epidural space. It provides sensory blockade, motor blockade, and sympathetic blockade depending on the concentration and volume of the drug used.

#### Anatomy and Mechanism of Action
*   **The Epidural Space:** This space is bounded by the ligamentum flavum posteriorly, the spinal periosteum laterally, and the dura mater anteriorly. It extends from the foramen magnum to the sacral hiatus and contains anterior nerve roots, posterior nerve roots, epidural veins, spinal nerves, lymphatics, and fat.
*   **Primary Site of Action:** The injected local anaesthetic primarily acts upon the spinal nerve roots located in the epidural space. Small amounts of the drug may also diffuse into the subarachnoid space and act on the spinal cord or permeate through the intervertebral foramina to produce paravertebral blocks.

> [!warning] Diagram Alert
> Cross-section of the vertebral column illustrating the anatomical layers from skin to spinal cord, highlighting the epidural space and subarachnoid space for needle placement

#### Types of Epidural Anaesthesia Based on Injection Site
1.  **Thoracic Epidural Anaesthesia:**
    *   Injected in the mid-thoracic region. 
    *   The epidural space here is relatively narrow, requiring a smaller volume of the drug.
    *   Produces a wide segmental band of [[analgesia]] involving middle and lower thoracic dermatomes. 
    *   Commonly used for pain relief following thoracic or upper abdominal surgeries.
2.  **Lumbar Epidural Anaesthesia:**
    *   Injected in the lumbar region.
    *   Requires a relatively large volume of drug because the space is wider.
    *   Produces anaesthesia of the lower abdomen, pelvis, and hind limbs.
3.  **Caudal Anaesthesia:**
    *   Injected into the sacral canal through the sacral hiatus.
    *   Provides anaesthesia of the pelvic and perineal regions. 
    *   Frequently used for vaginal delivery, anorectal operations, and genitourinary operations.

#### Commonly Used Drugs in Epidural Anaesthesia

| Drug | Concentration / Dose | Clinical Notes |
| :--- | :--- | :--- |
| **[[Lidocaine]]** | 1% to 2% | Most frequently used intermediate-acting agent. 2% concentration used for obstetric analgesia and surgical block. |
| **Bupivacaine** | 0.5% to 0.75% (Surgical)<br>0.0625% to 0.25% (Analgesia) | Long-acting agent. Low concentrations used for labour analgesia (blocks pain without significant motor block). *Note: 0.75% is contraindicated in obstetrics due to severe cardiotoxicity*. |
| **Ropivacaine** | 0.2% to 0.75% | Similar to bupivacaine but has less cardiotoxicity and produces less motor blockade, making it highly valuable in obstetrics. |
| **Chloroprocaine** | 2% to 3% | Provides rapid onset and very short duration. However, associated with a higher risk of muscle tetany, back pain, and potential neurotoxicity if accidentally injected into the subarachnoid space. |

*   **[[Epinephrine]] Addition:** Adding epinephrine prolongs the duration of the block, reduces systemic absorption (reducing toxicity), and helps detect inadvertent intravascular injection.
*   **Opioid Adjuvants:** Low doses of epidural opioids (e.g., [[Fentanyl]], [[Morphine]]) are routinely combined with local anaesthetics. They act on presynaptic and postsynaptic [[opioid receptors]] in the dorsal horn of the spinal cord to provide excellent analgesia without causing motor, sensory, or autonomic block. 

#### Clinical Indications
*   **Painless Childbirth (Obstetric Analgesia):** Sensory block is achieved (4-5 segments higher than motor block) while preserving enough motor function for the mother to cooperate during labour.
*   **Prolonged Surgeries:** By placing an epidural catheter, local anaesthetic can be administered continuously, making it suitable for procedures of any duration.
*   **Postoperative Pain Relief:** Excellent for managing chronic and postoperative pain, which reduces the need for high doses of systemic opioids.

#### Spinal vs. Epidural Anaesthesia

| Feature | [[Spinal Anaesthesia]] | Epidural Anaesthesia |
| :--- | :--- | :--- |
| **Site of injection** | Subarachnoid space | Epidural space |
| **Onset of action** | Very rapid | Slower onset |
| **Volume of drug required** | Small volume | Much larger volume (higher risk of systemic toxicity) |
| **Duration capability** | Usually limited (single shot) | Continuous via epidural catheter |
| **Technical difficulty** | Easier (confirmed by [[cerebrospinal fluid]] leak) | Technically more difficult to perform |
| **Risk of Post Dural Puncture Headache (PDPH)** | High risk | Very low risk (dura is intact) |

#### Complications and Adverse Effects
*   **Systemic Toxicity:** Because larger volumes of local anaesthetic are required, there is a higher risk of systemic absorption or accidental intravenous injection leading to cardiovascular toxicity or CNS toxicity.
*   **Hypotension:** Due to sympathetic blockade causing venous pooling.
*   **Postoperative Urinary Retention:** Common due to the blockade of the pelvic autonomic outflow.
*   **Inadvertent Subarachnoid Injection:** If the large volume intended for the epidural space is accidentally injected into the subarachnoid space, it causes a massive spinal block, leading to severe respiratory paralysis and cardiovascular collapse. 
*   **Tachyphylaxis:** Can develop after repeated injections through the catheter.

***

**Mnemonic to remember the complications of Epidural Anaesthesia:**
**HURT**
*   **H**ypotension (from sympathetic block)
*   **U**rinary retention (postoperative)
*   **R**espiratory depression (if combined with systemic/epidural opioids or if accidental high spinal occurs)
*   **T**oxicity (Systemic toxicity due to the large volume of local anaesthetic required)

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
