---
status: pending
tags: []
subject: Obstetrics
topic: Diagnosis Of Pregnancy
up: 50
---

# First Trimester-diagnosis of Pregnancy

### Symptoms of Pregnancy in the First Trimester

The diagnosis of early pregnancy primarily relies on a combination of specific clinical symptoms, physical signs, and confirmatory laboratory or radiological investigations. 

*   **[[Amenorrhea]]**: This is the fundamental and most universal symptom of early pregnancy. A missed period in a healthy woman of reproductive age who previously experienced regular, spontaneous menstrual cycles should immediately raise the suspicion of pregnancy.
*   **Morning sickness (Nausea and [[Vomiting]])**: Very common in the first trimester. It is typically multifactorial in origin but can be significantly exacerbated by conditions such as multiple gestation, [[hydatidiform mole]], heartburn, and acid reflux.
*   **Frequency of micturition**: Often appears around 6 to 8 weeks of gestation.
*   **Fatigue and Generalized Malaise**: Usually pronounced in the first trimester, primarily due to the high circulating levels of [[progesterone]].
*   **Breast discomfort and Tenderness**: The breasts become enlarged and tender as a direct result of increasing levels of [[human chorionic gonadotropin]] (hCG) and other reproductive hormones.

### Physical Signs in the First Trimester

Physical signs become progressively evident as the first trimester advances, typically evaluated around 6 to 8 weeks of gestation. 

#### Breast Signs
*   Evident breast enlargement occurs.
*   Engorged superficial veins become visible directly under the skin.
*   The nipples and areola become increasingly pigmented.

#### Pelvic and Genital Signs
Careful internal examination yields highly characteristic signs related to the altered vascularity and consistency of the female reproductive organs.

| Sign Name | Clinical Feature | Time of Appearance |
| :--- | :--- | :--- |
| **Jacquemier's sign** / **Chadwick's sign** | A dusky hue or bluish discoloration of the vestibule, anterior vaginal wall, and cervix resulting from intense local vascular congestion. | Around 8th week. |
| **Osiander's sign** | Increased pulsations that can be distinctly felt through the lateral fornices of the vagina. | Around 8th week. |
| **Goodell's sign** | Marked softening of the cervix. In the non-pregnant state, the cervix feels firm like the tip of the nose, but during pregnancy, it feels soft like the lip of the mouth. | Around 6th week. |
| **Hegar's sign** | Marked softening of the uterine isthmus. Upon bimanual examination (with two fingers placed in the anterior fornix and the other hand on the abdomen behind the uterus), the examining fingers seem to closely appose or meet below the body of the [[uterus]]. | Evident between 6-8 weeks. |
| **Palmer's sign** | Rhythmic, regular uterine contractions elicited during bimanual examination. | Appears early (4-8 weeks). |

> [!warning] Diagram Alert
> Illustration of a bimanual pelvic examination demonstrating Hegar's sign, showing the placement of the internal fingers in the anterior fornix and the external hand pressing on the abdomen to palpate the softened isthmus.

*Mnemonic to remember early pelvic signs:* **"CHOP"** 
* **C**hadwick's sign (Color change)
* **H**egar's sign (Half/isthmus softening)
* **O**siander's sign (Oscillating/pulsating fornices)
* **P**almer's sign (Pulsing/rhythmic contractions)

#### Uterine Changes
*   The shape of the uterus becomes progressively globular.
*   The overall size enlarges significantly, varying from the size of a hen's egg to a medium-sized orange by 6 to 8 weeks.

### Laboratory Investigations

Laboratory testing is the primary modality used to confirm the clinical suspicion of pregnancy. These tests rely on detecting beta-hCG in the maternal serum or urine.

*   **Urine pregnancy tests**: Modern clinical tests primarily use a sandwich [[enzyme-linked immunosorbent assay]] (ELISA). They are usually positive a few days after the first missed period and feature a threshold sensitivity of 20–50 mIU/mL. A first morning urine specimen is highly recommended because it contains the highest concentration of hCG.
*   **Direct agglutination test**: Uses latex particles coated with anti-hCG [[monoclonal antibodies]] mixed with urine, indicating a positive result through agglutination.
*   **Serum hCG testing**: The most accurate laboratory test, utilizing ELISA. It is highly sensitive, capable of detecting hCG levels as low as 1–2 mIU/mL, and can yield a positive result up to 5 days before the first missed period. 
*   **Monitoring hCG Trends**: Rapid or abnormally high rises in hCG levels may indicate complications such as molar pregnancy (hydatidiform mole), multiple gestation, or [[chromosomal abnormalities]]. 

### Sonographic Diagnosis

[[Ultrasonography]] is an invaluable tool for confirming an intrauterine pregnancy, accurately dating the gestation, and ruling out early pregnancy failures or [[ectopic pregnancy]]. Transvaginal sonography (TVS) is superior to transabdominal sonography (TAS) in early pregnancy as it does not require a full bladder and offers greater accuracy.

*   **Gestational sac**: The first definitive sonographic finding indicating pregnancy is the visualization of the gestational sac. On TVS, the sac is typically seen in an eccentric location when serum hCG levels reach 1000–1500 mIU/mL.
*   **Yolk sac**: The visualization of a yolk sac within the gestational sac is the first definitive sign that confirms the pregnancy is strictly intrauterine.
*   **Fetal cardiac activity**: Cardiac motion can be distinctly visualized using TVS at approximately 6 weeks, specifically when the embryonic pole has a crown-rump length (CRL) of 5 mm. 
*   **Gestational Age Estimation**: The crown-rump length (CRL) is considered an exceptionally accurate measure for determining the exact gestational age in the first trimester.

> [!warning] Diagram Alert
> Transvaginal ultrasound image showing an early intrauterine gestational sac with a visible yolk sac and a measurable embryonic pole (Crown-Rump Length) alongside fetal cardiac activity.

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
