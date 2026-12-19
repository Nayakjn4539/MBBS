---
status: pending
tags: []
  
subject: Obstetrics
topic: The Fetus
up: 28
---
# Fetal Physiology

### Fetal Growth and Endocrine Regulation

The physiological mechanisms directing fetal growth are fundamentally different from those in postnatal life. During intrauterine development, growth is predominantly regulated by insulin-like growth factor-1 (IGF-1), [[insulin]], and various other growth factors. Unlike postnatal growth, which heavily relies on [[growth hormone]], fetal growth relies primarily on these local and placental hormones. Additionally, the fetal thyroid gland and its synthesized [[Thyroid Hormones|thyroid hormone]] are absolutely essential for normal somatic growth and the complex process of brain development. The fetal thyroid exhibits a significantly greater affinity for [[iodine]] than the maternal thyroid.

### Fetal Hematopoiesis

The production of `fetal blood shifts across different organ systems throughout gestation.

- **14th day:** Hematopoiesis is first demonstrated during the embryonic phase in the yolk sac.
- **10th week:** The liver takes over as the major site of red cell production. The significant and rapid enlargement of the early fetal liver is directly attributed to this intense erythropoietic function.
- **Mid-to-Late Pregnancy:** Erythropoietic sites gradually extend to involve the [[spleen]] and the `bone marrow.
- **Near Term:** The bone marrow solidifies its role as the primary site of red cell production.

_Mnemonic to remember the chronological sites of fetal hematopoiesis:_
**Y**oung **L**ivers **S**ynthesize **B**lood
(`Yolk sac` $\rightarrow$ `Liver` $\rightarrow$ `Spleen` $\rightarrow$ `Bone marrow`)

Early [[erythropoiesis]] is characterized as megaloblastic erythropoiesis, but as the fetus approaches term, it successfully transitions into normoblastic erythropoiesis.

> [!warning] Diagram Alert
> flowchart showing the chronological sites of fetal hematopoiesis from yolk sac to bone marrow

### Fetal Hemoglobin Variants

The composition of [[hemoglobin]] within the fetal erythrocytes undergoes significant physiological changes as the fetus matures:

1.  **5 to 8 weeks:** The embryo manufactures unique early hemoglobins including Hb Gower 1 ($\xi$ and $\epsilon$ chains), sHb Gower 2 ($\alpha$ and $\epsilon$ chains), and Hb Portland ($\xi$ and $\gamma$ chains).
2.  **First half of pregnancy:** Fetal hemoglobin or HbF ($\alpha$-2, $\gamma$-2) is the overwhelmingly dominant type.
3.  **24 weeks onwards:** Adult hemoglobin or HbA ($\alpha$-2, $\beta$-2) begins to appear in the fetal circulation.
4.  **At Term:** About 75–80% of the total circulating hemoglobin remains `HbF`. Complete replacement of `HbF` by `HbA` occurs between 6 to 12 months after birth.

`Fetal hemoglobin` exhibits a significantly greater oxygen affinity than adult hemoglobin. This is biologically necessary for extracting oxygen across the placenta and is primarily due to the lower binding affinity of `HbF`to [[Oxygen Transport in Blood|2,3-diphosphoglycerate]] (2,3-DPG). Additionally,`HbF`is unique in its resistance to alkali denaturation, preventing the formation of alkaline hematin.

### Fetal Blood Indices at Term

| Parameter                            | Value at Term                                            |
| :----------------------------------- | :------------------------------------------------------- |
| **Total fetoplacental blood volume** | 125 mL/kg of fetal body weight                           |
| **RBC Count**                        | 5–6 million per cu mm                                    |
| **Hemoglobin (Hb)**                  | 16.5–18.5 gm%                                            |
| **Reticulocytes**                    | 5%                                                       |
| **Erythroblasts**                    | 10%                                                      |
| **RBC Lifespan**                     | Approximately 80 days (two-thirds of adult RBC lifespan) |

_Note: Group antigens and the Rh factor develop extremely early and have been demonstrated in fetal blood as early as 38 days after conception._

### Fetal Respiratory System

The fetal lungs undergo specialized biochemical maturation to prepare for extrauterine life. Surfactant is a critical lipoprotein complex synthesized and secreted by type II pneumocytes. The presence and adequate concentration of `surfactant` are absolutely essential to reduce surface tension and prevent alveolar collapse after birth. The production of this substance increases proportionately with advancing gestational age. Fetal breathing movements are observable and serve as an important parameter of fetal well-being.

### Fetal Gastrointestinal System and Liver Function

The fetus actively swallows [[amniotic fluid]], contributing to the formation of meconium in the lumen of the fetal intestines.

- **Composition of Meconium:** It is comprised of cellular debris, lanugo hair, vernix caseosa, and gastrointestinal glandular secretions.
- **Coloration:** The characteristic greenish-black color of `meconium` is imparted by the bile pigment biliverdin.
- **Clinical Significance:** Intrauterine passage of meconium can occur physiologically when the fetus is mature, but it may also reflect pathological vagal stimulation prompted by fetal hypoxia.

The `fetal liver` is functionally active and synthesizes essential [[plasma proteins]] and liver enzymes (such as AST, ALT, LDH, and GGT), the concentrations of which progressively increase with gestational age. Conversely, fetal prealbumin levels decrease as the fetus matures.

### Fetal Nervous System and Motor Activity

Unstimulated, passive fetal movements commence as early as 7 weeks of gestation. As the fetal central nervous system develops, these movements become more complex, sophisticated, and coordinated. By 20 to 30 weeks of gestation, general body movements organize into predictable rest-activity cycles. By 36 weeks, distinct behavioral states (e.g., quiet sleep, active sleep) are fully established in healthy, neurologically intact fetuses.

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
