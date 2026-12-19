---
status: pending
tags: []
subject: Surgery
topic: Urinary System
up: 434
---

# Varicocele

### Definition
A **varicocele** is the varicosity (dilatation, elongation, and tortuosity) of the pampiniform plexus of veins draining the testis. It is a common condition, often described clinically as feeling like a "bag of worms."

### Surgical Anatomy and Etiology
The condition is predominantly left-sided (90% of cases). The anatomical reasons for this predilection are crucial for exam questions:

| Feature | Left Testicular Vein | Right Testicular Vein |
| :--- | :--- | :--- |
| **Drainage** | Drains into the Left Renal Vein at a **right angle (90°)**. | Drains obliquely and directly into the Inferior Vena Cava (IVC). |
| **Length** | Longer course. | Shorter course. |
| **Valves** | Often absent at the orifice. | Usually present. |
| **Compression** | Compressed by the loaded Sigmoid Colon and between the Aorta and Superior Mesenteric Artery (Nutcracker effect). | Less likely to be compressed. |

> [!warning] Diagram Alert
> Draw the venous drainage of the testes. Show the Right Testicular Vein entering the IVC obliquely and the Left Testicular Vein entering the Left Renal Vein perpendicularly. Label the Aorta and SMA compressing the Left Renal Vein

**Types of Varicocele:**
1.  **Primary (Idiopathic):** usually occurs in adolescents/young adults. It **disappears** or reduces significantly when the patient lies down.
2.  **Secondary:** Occurs in older men (rapid onset >40 years). It **does not empty** on lying down. This is an important sign of retroperitoneal pathology, such as [[Renal Cell Carcinoma]] (tumor thrombus blocking the renal vein) or retroperitoneal tumors obstructing the testicular vein.

### Clinical Features
**Symptoms:**
*   **Asymptomatic:** Often discovered incidentally or during fertility workup.
*   **Pain:** Dull, dragging, aching sensation in the scrotum or groin. Typically worse in the evening or after standing/exercise and relieved by lying down.
*   **Swelling:** Patient may notice a scrotal mass.
*   **Infertility:** A major cause of male subfertility.

**Signs:**
*   **Side:** Usually left-sided. Bilateral in 15% of cases. Isolated right-sided varicocele is rare and warrants investigation for retroperitoneal pathology.
*   **Inspection:** Visible distended veins in the erect position. The scrotum may hang lower on the affected side.
*   **Palpation:**
    *   **"Bag of worms"** feel: The classic description of the tortuous veins.
    *   **Cough Impulse:** A fluid thrill-like impulse is felt on coughing.
    *   **Reducibility:** Reduces on lying down (Primary).
    *   **Testicular Atrophy:** The affected testis may be smaller and softer than the contralateral side.

### Special Clinical Tests
*   **Bow Sign:** The patient bends forward (bows); the varicocele reduces in size because this position reduces tension on the testicular vein and pampiniform plexus.
*   **Test for Secondary Varicocele:** If the swelling *does not* reduce when the patient is supine, suspect a secondary cause (e.g., renal tumor).

### Grading (Clinical)
Commonly used grading systems (e.g., Dubin and Amelar):

*   **Grade I (Small):** Palpable only during Valsalva maneuver.
*   **Grade II (Moderate):** Palpable without Valsalva maneuver (in standing position).
*   **Grade III (Large):** Visible through the scrotal skin from a distance (grossly visible).
*   **Subclinical:** Not palpable but detected on [[Doppler Ultrasound]].

### Pathophysiology of Infertility
Varicocele is the most common correctable cause of male infertility. Mechanisms include:
1.  **Hyperthermia:** Loss of the counter-current heat exchange mechanism leads to elevated scrotal temperature, depressing [[spermatogenesis]].
2.  **Reflux of Metabolites:** Reflux of renal and adrenal metabolites (e.g., catecholamines) down the vein into the testis.
3.  **Hypoxia:** Venous stasis leads to hypoxia and accumulation of waste products.
4.  **Oxidative Stress:** Increased reactive oxygen species damage sperm DNA.

### Investigations
1.  **Color Doppler Ultrasound (Scrotum):** The investigation of choice (IOC). It confirms diagnosis, assesses venous reflux (reversal of flow on Valsalva), measures vein diameter (>2-3mm), and measures testicular volume.
2.  **[[Semen Analysis]]:** Essential for infertility assessment. Often shows an "OAT" syndrome pattern:
    *   **O**ligospermia (low count).
    *   **A**sthenospermia (low motility).
    *   **T**eratospermia (abnormal morphology).
3.  **CECT Abdomen:** Indicated only if:
    *   Rapid onset varicocele in older male.
    *   Right-sided varicocele.
    *   Varicocele that does not empty on lying down.

### Management
**Conservative Management:**
*   Indicated for asymptomatic, small varicoceles with normal semen parameters.
*   **Scrotal Support:** Wearing tight underwear or a scrotal suspender.
*   Reassurance.

**Surgical Management:**
*   **Indications for Intervention:**
    *   Infertility (with abnormal semen parameters).
    *   Significant pain/discomfort not relieved conservatively.
    *   Cosmetic concerns (large Grade III).
    *   Testicular atrophy (especially in adolescents).

**Procedures:**
1.  **Surgical Ligation (Varicocelectomy):**
    *   **Palomo Operation:** Retroperitoneal high ligation of the testicular vein. (Disadvantage: higher recurrence and risk of hydrocele as lymphatics may be ligated).
    *   **Ivanissevich Operation:** Inguinal ligation.
    *   **Sub-inguinal Microsurgical Varicocelectomy:** Considered the **gold standard** due to lower recurrence rates and sparing of lymphatics/arteries.
    *   **Laparoscopic Ligation:** Good for bilateral cases.
2.  **Embolization:** Percutaneous radiographic embolization of the gonadal vein (using coils or sclerosants).

### Complications of Surgery
*   **[[Hydrocele]]:** Due to inadvertent ligation of lymphatics (most common complication).
*   **Recurrence:** Due to collateral venous channels.
*   **Testicular Atrophy:** Due to injury to the testicular artery (rare in microsurgery).

### Mnemonics
*   **OAT** for Semen Analysis findings: **O**ligospermia, **A**sthenospermia, **T**eratospermia.
*   **"Bag of Worms"**: The classic palpation finding.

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
