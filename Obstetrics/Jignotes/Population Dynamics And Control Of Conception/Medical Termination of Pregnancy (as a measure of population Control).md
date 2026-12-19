---
status: pending
tags: []
subject: Obstetrics
topic: Population Dynamics And Control Of Conception
up: 262
---

# Medical Termination of Pregnancy (context as a measure of population Control)

### [[Medical Termination of Pregnancy (MTP)]] (MTP)

MTP is defined as the deliberate termination of pregnancy by medical or surgical methods before the period of viability (less than 20 weeks of gestation or less than 500 g fetal weight). Within the context of population dynamics, MTP serves as an essential, safe, and legal backup for contraceptive failure to prevent unwanted pregnancies, thereby indirectly curbing population growth and maternal morbidity associated with unsafe abortions. 

### The [[Medical Termination of Pregnancy Act]] (MTP Act)
Formulated in 1971 by the Government of India and amended in 2002, this act aims to improve maternal health by preventing unsafe abortions, legalizing abortion services, and promoting access to safe facilities.

#### Indications for MTP
*   **Medical**: Continuation of pregnancy poses a risk to the life of the pregnant woman or may cause grave injury to her physical or mental health.
*   **Eugenic**: Substantial risk that the child would suffer from serious physical or mental abnormalities to be handicapped in life (e.g., Down’s syndrome, [[Anencephaly]]).
*   **Humanitarian**: Pregnancy caused by [[rape]].
*   **Socio-economic/Contraceptive Failure**: Pregnancy caused as a result of failure of any contraceptive device or method used by the couple.

#### Prerequisites and Regulations
*   **Who can perform**: A registered medical practitioner who holds a diploma or degree in obstetrics and gynecology, has 6 months of house surgeon training in the field, or has assisted in at least 25 MTPs in an authorized center and holds a certificate.
*   **Where it can be performed**: Only in hospitals established or maintained by the government or places approved by the government.
*   **Consent**: Termination requires the written consent of the woman only. The husband's consent is *not* required.

### Methods of Medical Termination of Pregnancy (MTP)
Depending on the gestational age, different methods are employed for MTP.

#### First Trimester Methods (Up to 12 weeks)
**Medical Methods**
*   [[Corticosteroid Antagonists#Mifepristone|Mifepristone]] alone.
*   Mifepristone and [[Misoprostol]] (most common and highly effective).
*   [[Methotrexate]] and Misoprostol.
*   Tamoxifen and Misoprostol.

**Surgical Methods**
*   Menstrual regulation.
*   Vacuum Aspiration (Manual or Electrical).
*   [[Medical Termination of Pregnancy (as a measure of population Control)#Suction Evacuation|Suction evacuation]] and curettage.
*   Rapid or slow [[Dilatation and evacuation]] (D&E).

#### Second Trimester Methods (13 to 20 weeks)
*   **Medical**: [[Prostaglandins]] like Misoprostol (PGE1), Carboprost (15-methyl PGF2α), and Dinoprostone (PGE2) used intravaginally, intramuscularly, or intra-amniotically.
*   **Surgical**: Dilatation and evacuation.
*   **Intrauterine instillation**: Intra-amniotic hypertonic solutions (hypertonic urea, hypertonic saline), or extra-amniotic ethacridine lactate.
*   Hysterotomy: Rare, reserved for cases where other methods fail or are contraindicated (e.g., presence of a fibroid in the lower uterine segment).

---

### Medical Abortion Protocol (First Trimester)
The combination of Mifepristone and Misoprostol is the recommended medical method, favored for being noninvasive and highly effective.
*   **Mechanism**: Mifepristone acts as a progesterone receptor antagonist, blocking progesterone support to the endometrium, causing decidual necrosis, cervical softening, and sensitization of the myometrium to prostaglandins. Misoprostol subsequently stimulates uterine contractions leading to expulsion.
*   **Dosage Protocol**: 
    *   200 mg of Mifepristone is given orally on Day 1.
    *   36-48 hours later (Day 3), 400 µg of Misoprostol is given orally or 800 µg is given vaginally.
    *   The patient is monitored for 4 hours for expulsion of the conceptus and re-examined after 10-14 days.
    *   This combipack (1+4) is approved by the DGHS, Government of India for MTP up to 63 days of pregnancy.

**Contraindications for Medical Abortion**
*   [[Ectopic pregnancy]].
*   Intrauterine contraceptive device (IUCD) in situ.
*   Chronic adrenal failure or concurrent long-term corticosteroid therapy.
*   Inherited porphyrias.
*   Severe [[Definition and Classification of Anemia|anemia]], [[Clotting Factors|coagulopathy]], or anticoagulant use.
*   Active [[Chronic Liver Disease|liver disease]] or uncontrolled seizure disorder.

---

### Surgical Abortion Protocols

#### Suction Evacuation
*   This is the most suitable method for first-trimester abortions between 7 and 15 weeks.
*   **Procedure**: Generally done under local anesthesia, conscious sedation, or paracervical block. After emptying the bladder, the cervix is visualized and dilated using graduated mechanical dilators or osmotic dilators. A suction cannula (e.g., Karman's cannula) is inserted, and negative pressure (200-250 mm Hg) is applied to suck out the products of conception.

#### Dilatation and Evacuation (D&E)
*   Performed once the cervix becomes soft, often pre-treated with Misoprostol or a laminaria tent. 
*   Involves mechanical dilatation followed by evacuation using an ovum forceps and curettage.

---

### Complications of Medical Termination of Pregnancy (MTP)
Although safe when performed by skilled personnel in authorized settings, MTP carries potential risks, especially if performed unsafely.

#### Immediate Complications
*   Hemorrhage and [[shock]] (due to uterine atony, cervical injury, or retained products).
*   [[Uterine perforation]] (common with a retroverted uterus during surgical evacuation).
*   Cervical laceration.
*   Incomplete abortion (presents with prolonged bleeding and cramping).
*   Pelvic sepsis or endometritis.
*   Acute pulmonary insufficiency (rare, due to trophoblastic embolization).

#### Remote Complications
*   Chronic pelvic pain and backache.
*   [[Dyspareunia]].
*   Secondary infertility due to tubal blockage resulting from post-abortal infection.
*   Increased risk of subsequent ectopic pregnancy.
*   [[Ashermann's Syndrome|Asherman's syndrome]] (intrauterine adhesions causing amenorrhea or hypomenorrhea).
*   Emotional depression or guilt.

> [!warning] Diagram Alert
> Flowchart depicting the protocol for Medical Termination of Pregnancy using Mifepristone and Misoprostol, including follow-up steps and management of incomplete abortion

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
