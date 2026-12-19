---
status: pending
tags: []
subject: Gynaecology
topic: Amenorrhea
up: 90
---

# Ashermann's Syndrome

### Asherman's Syndrome

**Asherman's Syndrome** (also known as **uterine synechiae** or **intrauterine adhesions**) is an acquired uterine condition characterized by the formation of scar tissue (adhesions) within the uterine cavity, leading to partial or complete obliteration of the cavity. It is a significant cause of [[secondary amenorrhea]], hypomenorrhea, and infertility.

### Etiology and Risk Factors

The primary cause is trauma to the **basal layer** (stratum basalis) of the endometrium, often occurring when the uterus is pregnant or recently pregnant.

*   **Traumatic Curettage (Most Common):**
    *   **Postpartum Curettage:** The gravid or recently postpartum uterus is soft and vulnerable. Excessive curettage for [[postpartum hemorrhage]] (PPH) or retained placental tissue is the most common cause.
    *   **Abortion:** Dilatation and curettage (D&C) for missed abortion, incomplete abortion, or [[Medical Termination of Pregnancy (MTP)]] (MTP).
*   **Infections:**
    *   **Genital Tuberculosis:** An important cause in developing countries like India. It leads to the destruction of the endometrium and fibrosis.
    *   **Schistosomiasis**.
    *   **Puerperal Sepsis:** Infection following delivery can predispose to adhesion formation.
*   **Uterine Surgery:**
    *   [[Cesarean section]].
    *   [[Myomectomy#Myomectomy|Myomectomy]].
    *   **Metroplasty** or **Septoplasty**.
    *   **Uterine Artery Embolization:** Used for the treatment of uterine fibroids.

### Pathophysiology

*   The endometrium consists of two layers: the functional layer (shed during menstruation) and the basal layer (regenerates the functional layer).
*   Injury to the **basal layer** prevents normal regeneration of the endometrium during the [[menstrual cycle]].
*   This leads to the formation of fibrous bands (synechiae) between the anterior and posterior uterine walls, causing the cavity to adhere and shrink.

### Clinical Features

The presentation varies based on the extent of adhesions:

*   **Menstrual Disorders:**
    *   **Hypomenorrhea:** Scanty menstrual bleeding. This is the **most characteristic/typical symptom** of Asherman's syndrome.
    *   **Secondary Amenorrhea:** Complete cessation of menses due to total cavity obliteration or destruction of the endometrium.
    *   **Dysmenorrhea:** Painful menstruation caused by obstruction of menstrual flow (hematometra) if the cervix or lower uterine segment is blocked while the upper cavity remains functional.
*   **Reproductive Issues:**
    *   **Infertility:** Due to occlusion of the tubal ostia, interference with sperm migration, or failure of [[implantation]].
    *   **Recurrent Pregnancy Loss (RPL):** Recurrent miscarriage due to insufficient normal endometrial surface for placentation.
    *   **Obstetric Complications:** If pregnancy occurs, there is a higher risk of placenta accreta, [[preterm labor]], and postpartum hemorrhage.

### Diagnosis

**1. Hormonal Challenge Tests**
*   **Progesterone Challenge Test:** Typically **Negative** (no withdrawal bleeding), as the endometrium is not primed or is scarred.
*   **Estrogen + Progesterone Challenge Test:** **Negative** (failure to bleed). This distinguishes uterine causes from hypothalamic-pituitary causes. If the ovaries and pituitary are functioning but the uterus does not bleed despite exogenous hormone stimulation, the defect lies in the endometrium or outflow tract.

**2. Hysterosalpingography (HSG)**
*   Used as an initial screening tool.
*   **Findings:**
    *   **Irregular filling defects** within the uterine cavity.
    *   **"Honeycomb appearance"** due to multiple adhesions.
    *   **"Moth-eaten appearance"** characterized by multiple filling defects with irregular margins.
    *   Complete obliteration of the cavity in severe cases.

> [!warning] Diagram Alert
> HSG showing irregular filling defects or a "moth-eaten" appearance of the uterine cavity

**3. Saline Infusion Sonography (SIS)**
*   Also known as a **saline hysterogram**.
*   Involves instilling saline into the uterus during transvaginal ultrasonography.
*   Can demonstrate synechiae or obliteration of the cavity.

**4. Hysteroscopy (Gold Standard)**
*   It is the **Investigation of Choice (IOC)**.
*   Allows for direct visualization of the adhesions (synechiae).
*   It is both **diagnostic and therapeutic**.
*   Adhesions may appear as thin, fragile bands or thick, fibrous connective tissue.

**5. Endometrial Culture**
*   Performed if genital tuberculosis is suspected as the underlying cause.

### Management

The primary goal is to restore the uterine cavity shape and endometrial function.

**1. Surgical Management**
*   **Hysteroscopic Adhesiolysis:** The standard treatment. Adhesions are divided under direct vision using scissors, electrosurgery, or laser.
*   Ideally done under fluoroscopic or laparoscopic guidance to prevent uterine perforation in severe cases.

**2. Prevention of Recurrence**
Since adhesions tend to reform after lysis, preventive measures are crucial:
*   **Intrauterine Device (IUD):** A **pediatric Foley catheter** (balloon) or an IUCD (like a Lippes Loop) is inserted into the uterine cavity immediately after surgery to keep the uterine walls separated.
*   **Hormonal Therapy:** High-dose **Estrogen** is prescribed (e.g., conjugated estrogens) to stimulate rapid endometrial regeneration and cover the raw surfaces. This is followed by a progestin to induce a withdrawal bleed. Treatment typically continues for about 3 months.

**3. Treatment of Underlying Cause**
*   If **Genital Tuberculosis** is diagnosed, anti-tubercular therapy (ATT) must be initiated. Corrective surgery for fertility in genital TB generally has a poor prognosis and is often contraindicated.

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
