---
status: pending
tags: []
subject: Obstetrics
topic: Abnormalities Of The Puerperium
up: 215
---

# Obstetric Palsies

### Maternal Obstetric Palsies (Postpartum Neuropathy)

**Obstetric palsies** (also known as **postpartum neuropathy** or **maternal obstetric nerve palsy**) refer to peripheral nerve injuries that become evident during the **puerperium**. These neuropathies are primarily caused by physical trauma to the nerves during labor and delivery, typically resulting from traction, direct compression, or vascular injury (ischemia). 

The incidence has significantly decreased in modern obstetric practice, but it remains an important cause of maternal morbidity, characterized by transient or, rarely, permanent paralysis. 

#### Etiology and Risk Factors
The pathogenesis typically revolves around ischemic nerve damage or mechanical crushing of the nerve fibers.
*   **Prolonged Labor**: Direct compression of the pelvic nerves by the descending **fetal head**.
*   **Instrumental Delivery**: Application of **obstetric forceps** (especially midforceps operations) can directly crush nerves against the bony pelvis.
*   **Improper Positioning**: Prolonged or extreme positioning, such as acute flexion of the hips in the **lithotomy position** or prolonged squatting.
*   **Fetal Macrosomia**: Large fetal size increases the compressive forces against the maternal pelvis.
*   **Regional Anesthesia**: **Spinal anesthesia** or **epidural analgesia** can mask the pain of nerve compression, preventing the mother from shifting position. Additionally, direct needle trauma, neurotoxicity, or **[[epidural hematoma]]** can cause nerve deficits.
*   **Pelvic Hematomas**: Collections of blood, such as a **piriformis muscle hematoma**, can exert secondary pressure on adjacent nerve roots.

#### Commonly Affected Nerves and Clinical Presentation

| Affected Nerve | Root Origin | Mechanism of Injury | Clinical Presentation |
| :--- | :--- | :--- | :--- |
| **Lumbosacral trunk** | L4, L5 | Direct compression by the **fetal head** or **forceps blades** against the **sacral ala** during descent into the pelvis. | **Foot drop** (weakness in ankle dorsiflexion), numbness over the lateral aspect of the calf and dorsum of the foot. |
| **Femoral nerve** | L2, L3, L4 | Extreme hyperflexion, abduction, and external rotation of the thighs in the **lithotomy position** (compresses the nerve against the **inguinal ligament**). | Inability to climb stairs or extend the knee, loss of the **patellar reflex**, sensory loss over the anterior thigh and medial calf. |
| **Common peroneal nerve** | L4, L5, S1, S2 | Compression of the lateral aspect of the knee (fibular neck) against hard **stirrups** or due to prolonged squatting. | **Foot drop**, foot inversion weakness, sensory loss over the lateral calf and dorsum of the foot. |
| **Obturator nerve** | L2, L3, L4 | Compression by the fetal head against the pelvic sidewall during a difficult delivery. | Weakness in thigh adduction, sensory loss over the medial aspect of the thigh. |

#### Diagnosis and Evaluation
*   **Detailed Neurological Examination**: Essential to localize the lesion. Assess motor strength, sensory deficits, and deep tendon reflexes.
*   **Differentiating from Spinal Complications**: It is critical to rule out central causes like **spinal epidural hematoma** or **spinal epidural abscess** if the patient had neuraxial anesthesia. These require urgent **[[magnetic resonance imaging]]** (MRI).
*   **Electromyography (EMG) and Nerve Conduction Studies (NCS)**: Usually deferred unless symptoms persist beyond 3 to 4 weeks, to determine the exact site of injury and establish a baseline for recovery.

> [!warning] Diagram Alert
> flowchart showing the diagnostic algorithm for postpartum lower extremity weakness, differentiating peripheral neuropathies from central spinal emergencies

#### Management and Prognosis
The vast majority of **obstetric palsies** represent a **neurapraxia** (a temporary conduction block) rather than complete nerve disruption. 
*   **Observation and Reassurance**: Most women exhibit transient weakness and paralysis, with a spontaneous recovery beginning within 72 hours and resolving fully within 6 to 8 weeks.
*   **Physiotherapy**: Essential to prevent muscle atrophy and joint contractures during the recovery period. 
*   **Orthotic Devices**: If a **foot drop** is present, an **ankle-foot orthosis** (AFO) or splint is prescribed to stabilize the gait, prevent tripping, and stretch the Achilles tendon.
*   **[[Teratology and prescribing in pregnancy#Analgesics|Analgesics]]**: For neuropathic pain management (e.g., **[[gabapentin]]**, **pregabalin**, or simple **NSAIDs**).

*Mnemonic to remember the common nerves injured in obstetric positioning/labor:* **L**aboring **F**emales **C**an **O**ccasionally **P**anic
*   **L**umbosacral trunk
*   **F**emoral nerve
*   **C**ommon peroneal nerve
*   **O**bturator nerve
*   **P**udendal nerve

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
