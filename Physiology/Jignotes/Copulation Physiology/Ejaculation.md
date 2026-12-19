---
status: pending
tags: []
subject: Physiology
topic: Copulation Physiology
up: 1054
---

# Ejaculation

Ejaculation is the culmination of the male sexual act, representing the propulsion of semen out of the urethra and into the female genital tract. It is a highly coordinated, two-part reflex mechanism integrated in the spinal cord that involves both the autonomic and somatic nervous systems.

> [!warning] Diagram Alert
> Flowchart illustrating the neuro-reflex arc of the male sexual act, detailing afferent pathways from the glans penis to the spinal cord and efferent pathways mediating emission and ejaculation

### Phases of Ejaculation
The process of expelling semen is classically divided into two sequential phases: [[Emission]] and Ejaculation proper.

#### 1. Emission
Emission is the forerunner to ejaculation and involves the delivery and mixing of seminal components in the internal urethra. 
*   When sexual stimulation becomes intensely strong, reflex centers emit sympathetic impulses.
*   The vas deferens and the ampulla contract to expel spermatozoa into the internal urethra.
*   Simultaneously, the muscular coat of the [[prostate gland]] and the [[seminal vesicles]] contract.
*   Prostatic fluid and seminal fluid are expelled into the urethra, pushing the sperm forward. 
*   These components mix with mucus previously secreted by the [[bulbourethral glands]] to form semen.

#### 2. Ejaculation Proper
This phase is the actual physical expulsion of semen from the body.
*   The filling of the internal urethra with semen generates sensory signals that provide a sudden feeling of fullness in the internal genital organs.
*   These sensory signals excite rhythmic contractions of the [[internal genital organs]].
*   Simultaneously, intense contractions of the bulbocavernosus muscle and ischiocavernosus muscle (skeletal muscles) occur, compressing the bases of the penile erectile tissue.
*   This combination creates wavelike increases in pressure within the erectile tissue and genital ducts, forcefully "ejaculating" the semen from the urethra to the exterior.

### Neural Control and Reflex Arc

The ejaculatory reflex relies on a complex interplay between sensory inputs and motor outputs across different spinal segments.

*   **Afferent (Sensory) Pathway:** Sensory impulses triggered by touch receptors in the glans penis are transmitted via the pudendal nerve to the sacral segments of the spinal cord.
*   **Efferent (Motor) Pathways:**
    *   **Emission:** This is primarily a **sympathetic response**. Sympathetic impulses leave the spinal cord at the T12 to L2 spinal segments (or L1, L2) and travel through the hypogastric nerve and pelvic sympathetic nerve plexuses to target the smooth muscle of the genital ducts. 
    *   **Ejaculation Proper:** This involves both sympathetic (smooth muscle) and **somatic motor** (skeletal muscle) pathways. The spinal reflex centers are located in the lowest lumbar and upper sacral segments (L5, S1-S3 spinal segments). The motor pathways to the skeletal muscles traverse the first to third sacral roots and the pudendal nerve.
*   **Neurotransmitters:** Recent evidence proposes that [[carbon monoxide]] (CO) acts as a critical neurotransmitter in the neural circuit of ejaculation. Ejaculatory performance is markedly diminished when the gene responsible for heme oxygenase-2 (HO2), the enzyme that catalyzes CO formation, is knocked out.

> **Mnemonic for the Male Sexual Response:**
> **"Point and Shoot"**
> *   **P**oint = **P**arasympathetic nervous system mediates [[Erection]].
> *   **S**hoot = **S**ympathetic nervous system mediates Emission and Ejaculation.

### Orgasm and Resolution
*   **Male Orgasm:** The entire period encompassing both emission and ejaculation is termed the male orgasm. It is accompanied by rhythmic contractions of pelvic muscles and sometimes trunk muscles, causing thrusting movements of the pelvis to propel semen into the deepest recesses of the vagina.
*   **Resolution:** Following orgasm, male sexual excitement dissipates rapidly (within 1 to 2 minutes), and the erection ceases. 

### Comparison of Emission and Ejaculation Proper

| Feature | Emission | Ejaculation Proper |
| :--- | :--- | :--- |
| **Definition** | Movement of sperm and glandular fluids into the internal urethra | Propulsion of semen out of the urethra to the exterior |
| **Primary Nervous System** | Sympathetic Nervous System | Somatic Nervous System (with sympathetic involvement) |
| **Spinal Cord Segments** | T12 – L2 | L5, S1 – S3 |
| **Efferent Nerves** | Hypogastric nerve, Pelvic sympathetic plexuses | Pudendal nerve |
| **Effector Tissues** | Smooth muscle of vas deferens, prostate, and seminal vesicles | Skeletal muscles (bulbocavernosus muscle, ischiocavernosus muscle) |

### Applied Physiology
*   **Retrograde Ejaculation:** A condition where semen enters the urinary bladder instead of emerging through the penis during orgasm. It commonly occurs in patients with [[diabetes mellitus]] due to autonomic neuropathy affecting the internal urethral sphincter.
*   **Premature Ejaculation:** A clinical condition characterized by ejaculation occurring prior to or shortly after sexual penetration, often causing psychological distress.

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
