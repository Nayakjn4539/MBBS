---
status: pending
tags: []
subject: Gynaecology
topic: Pelvic Inflammatory Diseases
up: 221
---

### Chronic Pelvic Inflammatory Disease

**Chronic pelvic inflammatory disease (Chronic PID)** is a condition resulting from the long-standing inflammation of the upper female genital tract, often following inadequately treated or recurrent episodes of acute [[pelvic inflammatory disease]]. It involves the uterus, [[fallopian tubes]], [[ovaries]], and adjacent pelvic structures.

#### Etiology and Risk Factors
*   **Recurrent Infection:** Often a sequela of recurrent or inadequately treated acute PID caused by organisms like *Chlamydia trachomatis* or *Neisseria gonorrhoeae*.
*   **Genital tuberculosis:** A common cause of chronic PID, especially in virgin females. It spreads hematogenously, primarily affecting the fallopian tubes (ampulla).
*   **Medical History:**
    *   Past history of [[sexually transmitted diseases]] (STDs).
    *   Use of intrauterine contraceptive device (IUCD).
    *   History of puerperal or post-abortal sepsis.

#### Pathology and Sequelae
Chronic inflammation leads to fibrosis, scarring, and adhesion formation within the pelvis.
*   **Hydrosalpinx:** The fimbrial end of the fallopian tube gets blocked, and the tube distends with clear fluid, becoming retort-shaped.
*   **Pyosalpinx:** The tube is distended with pus.
*   **Tubo-ovarian mass:** Inflammatory mass involving the tube and ovary, where they become adherent and anatomically indistinct.
*   **Frozen pelvis:** In advanced stages, dense adhesions bind the pelvic organs (uterus, adnexa, bowel, omentum) together, restricting mobility.
*   **[[Fitz-Hugh-Curtis syndrome]]:** Perihepatitis characterized by "violin string" adhesions between the liver capsule and the anterior abdominal wall.

#### Clinical Features
**Symptoms**
*   **[[Chronic pelvic pain]]:** Lower abdominal dull aching pain, often radiating to the back.
*   **[[Dyspareunia]]:** Deep-seated pain during intercourse due to adhesions or fixed retroversion of the uterus.
*   **Congestive dysmenorrhea:** Pain starts a few days before menstruation and intensifies with bleeding.
*   **Menstrual Irregularities:** Menorrhagia (heavy bleeding) or irregular cycles due to pelvic congestion or ovarian involvement.
*   **Infertility:** Due to tubal blockage (hydrosalpinx, adhesions) or ovarian dysfunction.
*   **Vaginal Discharge:** May be present, sometimes blood-stained.

**Signs (Physical Examination)**
*   **Abdominal Examination:** Tenderness in the lower abdomen or a palpable mass arising from the pelvis.
*   **Speculum Examination:** Vaginal or cervical discharge may be observed.
*   **Bimanual Pelvic Examination:**
    *   **Uterus:** Often fixed, retroverted, and tender.
    *   **Adnexa:** Thickened, tender, or palpable masses (hydrosalpinx or tubo-ovarian mass).
    *   **General:** "Frozen pelvis" feel where pelvic organs are immobile and hard due to extensive fibrosis.

#### Diagnosis
Diagnosis is often difficult clinically and relies on history and imaging.
*   **Ultrasound (Transvaginal sonography):**
    *   **Hydrosalpinx:** Appears as a fluid-filled, retort-shaped cystic structure.
    *   **Specific Signs:**
        *   **Beads on a string appearance:** Hyperechoic mural nodules on the cross-section of the tube.
        *   **Cogwheel sign:** Due to thickened endosalpingeal folds.
        *   **Waist sign:** Indentations on opposite sides of the cystic mass.
*   **Laparoscopy (Gold Standard):**
    *   Allows direct visualization of pelvic organs.
    *   Findings include dilated tubes, adhesions (violin string adhesions in Fitz-Hugh-Curtis syndrome), pyosalpinx, or tubo-ovarian masses.
    *   Permits biopsy (e.g., for Genital tuberculosis) and drainage of abscesses.
*   **Others:**
    *   **ESR/CRP:** Inflammatory markers may be elevated.
    *   **Endometrial Biopsy/Culture:** To rule out tuberculosis or chronic endometritis.

> [!warning] Diagram Alert
> ultrasound appearance of hydrosalpinx showing the 'cogwheel sign' and 'beads on a string' sign

#### Differential Diagnosis
*   [[Endometriosis]] (Shared symptoms: dysmenorrhea, dyspareunia, infertility).
*   [[Ectopic pregnancy]] (Chronic).
*   Ovarian cysts/tumors.
*   [[Irritable bowel syndrome]].

#### Management
**Medical Management**
*   **Antibiotics:** Broad-spectrum antibiotics (oral or IV) covering Chlamydia, Gonorrhea, and anaerobes (e.g., Doxycycline, Metronidazole, Ceftriaxone).
*   **Analgesics:** NSAIDs for pain relief and anti-inflammatory effect.
*   **Specific Therapy:** Anti-tubercular therapy (ATT) if Genital tuberculosis is confirmed.

**Surgical Management**
Indicated for persistent pain, infertility, large masses, or failure of medical therapy.
*   **Laparoscopy:**
    *   **Adhesiolysis:** Release of adhesions to relieve pain and improve fertility.
    *   **Drainage:** Of pyosalpinx or abscesses.
*   **[[Septic Abortion#Laparotomy|Laparotomy]]:**
    *   **Salpingo-oophorectomy:** Removal of the affected tube and ovary (unilateral or bilateral).
    *   **Hysterectomy:** [[Total abdominal hysterectomy]] with bilateral salpingo-oophorectomy (TAH-BSO) may be required for severe cases with frozen pelvis or completed family.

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
