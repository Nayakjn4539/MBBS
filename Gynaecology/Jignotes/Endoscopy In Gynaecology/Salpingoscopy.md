---
status: pending
tags: []
subject: Gynaecology
topic: Endoscopy In Gynaecology
up: 337
---

# Salpingoscopy

### Salpingoscopy (Endoscopic Evaluation of the Fallopian Tube)

**Salpingoscopy** refers to the endoscopic visualization of the fallopian tube. While the term specifically denotes visualizing the tubal lumen (endosalpinx), in general gynecological practice and the provided texts, the evaluation and management of the fallopian tubes are primarily conducted via **Laparoscopy**.

### 1. Anatomical Considerations for Endoscopy
To effectively evaluate the Fallopian Tube, one must understand its segments:
*   **Intramural (Interstitial):** The portion within the uterine wall.
*   **Isthmus:** The narrowest part; acts as the **anatomical sphincter** of the tube.
*   **Ampulla:** The widest part; most common site for [[Fertilization]] and **[[Ectopic Pregnancy]]**.
*   **Infundibulum:** The distal end containing fimbriae responsible for ovum pickup.

### 2. Diagnostic Assessment (Laparoscopy)
**Laparoscopy** is considered the **gold standard** for diagnosing tubal pathology and [[Endometriosis]], offering superior sensitivity and specificity compared to imaging modalities like [[Hysterosalpingography]] (HSG).

#### A. Indications
*   **Infertility:** To assess tubal patency and tubo-peritoneal factors (adhesions).
*   **[[Chronic Pelvic Pain]]:** To identify adhesions, endometriosis, or chronic [[Pelvic Inflammatory Disease]] (PID).
*   **Suspected Ectopic Pregnancy:** For diagnosis and treatment when Beta-hCG and ultrasound are inconclusive or the patient is hemodynamically stable.

#### B. Chromopertubation (Tubal Patency Test)
*   **Procedure:** A dilute dye (e.g., Methylene blue) is injected through the Cervix into the uterine cavity while visualizing the fimbrial ends via the laparoscope.
*   **Positive Test:** Free spill of dye from the fimbrial end indicates patent tubes.
*   **Negative Test:** No spill suggests tubal blockage (cornual or distal).

### 3. Pathological Findings
Endoscopy allows direct visualization of various tubal pathologies:

#### A. Pelvic Inflammatory Disease (PID) & Adhesions
*   **Acute Salpingitis:** Tubes appear edematous and hyperemic.
*   **Hydrosalpinx:** Distal blockage leads to fluid accumulation, creating a retort-shaped cystic mass.
*   **Adhesions:**
    *   **Fitz-Hugh-Curtis Syndrome:** "Violin string" adhesions between the liver capsule and peritoneum.
    *   **Peritubal Adhesions:** Can distort the tubo-ovarian relationship, causing mechanical infertility.

#### B. Endometriosis
*   **Appearance:** Typical **"powder-burn"** or "gunshot" lesions (black/brown nodules).
*   **Subtle Lesions:** Red flame-like spots, clear vesicles, or white scarring on the tubal serosa or peritoneum.
*   **Deep Infiltrating Endometriosis:** May involve the uterosacral ligaments and cul-de-sac, causing obliteration and anatomical distortion.

#### C. Ectopic Pregnancy
*   **Tubal Pregnancy:** 95% of ectopic pregnancies occur in the fallopian tube.
*   **Sites:** Ampulla (most common) > Isthmus > Fimbrial.
*   **Appearance:** Distended tube with a purple/blue hue due to hematosalpinx.

### 4. Operative Procedures (Tubal Surgery)
Laparoscopy allows for therapeutic interventions (Operative Laparoscopy).

| Procedure | Indication | Technique |
| :--- | :--- | :--- |
| **Salpingostomy** | Unruptured ectopic pregnancy (to preserve tube) | A linear incision is made on the antimesenteric border; products of conception are removed; incision left to heal by secondary intention. |
| **Salpingectomy** | Ruptured ectopic, Hydrosalpinx (before IVF), or completed family | Complete removal of the fallopian tube. Essential to coagulate the mesosalpinx vessels. |
| **Adhesiolysis** | Peritubal adhesions (Mechanical Infertility) | Lysis of adhesions using scissors, ultrasonic shears, or electrosurgery to restore tubo-ovarian anatomy. |
| **Tubal Sterilization** | Permanent Contraception | Bipolar electrocoagulation, application of **Falope rings**, or **Hulka/Filshie clips** to occlude the tube. |

### 5. Comparison: Laparoscopy vs. Hysterosalpingography (HSG)

| Feature | **Hysterosalpingography (HSG)** | **Laparoscopy (Endoscopy)** |
| :--- | :--- | :--- |
| **Type** | Radiographic (X-ray with contrast) | Surgical (Direct Visualization) |
| **Tubal Patency** | Shows spill (indirect) | Direct visualization of dye spill (Chromopertubation) |
| **Mucosal Status** | Can show mucosal folds (limited) | Only visualized if Salpingoscopy (intraluminal) is specifically performed; Laparoscopy sees serosa. |
| **Adhesions** | Cannot detect peritubal adhesions well | **Gold Standard** for adhesions and endometriosis. |
| **Therapeutic** | Limited (may flush mucus plugs) | extensive (Lysis, excision, reconstruction). |

### 6. Diagram Alert
> [!warning] Diagram Alert
> Laparoscopic view of the pelvis showing the uterus, fallopian tubes, and ovaries. Highlight a hydrosalpinx on one side (dilated, fluid-filled tube) and an ectopic pregnancy on the other (distended, purple mass in the ampulla).

### 7. Complications
*   **Hemorrhage:** From the mesosalpinx during salpingectomy.
*   **Thermal Injury:** To the bowel or ureter during coagulation.
*   **Failure:** Persistent trophoblastic tissue after salpingostomy (requires follow-up Beta-hCG).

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
