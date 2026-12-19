---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 152
---

# Hypothyroidism in mother

### Hypothyroidism in Mother: Effect on Fetus and Neonate

**Role of Maternal Thyroid Hormones in Fetal Development**
* The fetal [[thyroid gland]] begins to synthesize hormones only around the 12th week of gestation, and its intrinsic production remains low initially.
* Before this period, and continuing throughout the entire gestation, the fetus relies heavily on maternal free thyroxine (T4).
* Maternal T4 crosses the placenta and is converted into [[triiodothyronine]] (T3) in the fetal compartment, which is absolutely essential for normal fetal neurodevelopment and early brain growth.

**Adverse Fetal Outcomes**
Maternal [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]], which in developing nations is most commonly caused by severe maternal iodine deficiency, can lead to significant obstetric and fetal complications:
* Increased risk of abortions and [[Still births and Neonatal deaths#Stillbirths|stillbirths]].
* Increased overall [[perinatal mortality]] and infant mortality.
* Increased risk of structural [[congenital anomalies]].
* Fetoplacental insufficiency, which negatively influences ongoing brain development.

**Effects on the Neonate and Infant**
Depending on the severity and etiology, maternal hypothyroidism can manifest in the newborn in several distinct ways:

#### 1. Endemic Cretinism
This condition arises from severe maternal iodine deficiency during pregnancy, leading to critically inadequate availability of T4 to the fetus. It produces permanent and severe neurodevelopmental damage and presents in two primary forms:
* **Neurological cretinism**: Manifests predominantly with severe mental retardation, profound hearing impairment or deaf-mutism, spastic diplegia, and squint.
* **Myxoedematous cretinism**: Characterized primarily by severe developmental delay and [[Somatotropes|dwarfism]].

*Mnemonic to remember features of Neurological Cretinism:* **MADS** 
(**M**ental retardation, **A**uditory issues/deaf-mutism, **D**iplegia (spastic), **S**quint)

#### 2. Neonatal Goiter and Congenital Hypothyroidism
* Infants born to mothers with severe iodine deficiency can develop a neonatal goiter, hyperthyrotropinaemia, and [[congenital hypothyroidism]].
* Because the human brain has only reached about one-third of its full adult size at birth and continues rapid growth until the end of the second year, uncorrected neonatal hypothyroidism persists into infancy, causing irreversible mental retardation and delayed physical development.

#### 3. Iatrogenic Hypothyroidism (Medication-Induced)
* If a pregnant mother is being treated for hyperthyroidism, the transplacental passage of [[antithyroid drugs]] (ATDs) or iodides can heavily suppress the fetal thyroid gland.
* This exposure results in fetal or neonatal hypothyroidism and the formation of congenital goiters.
* **Clinical Alert**: These medication-induced goiters can occasionally grow large enough to cause critical respiratory obstruction and [[stridor]] in the neonate immediately after birth.

> [!warning] Diagram Alert
> Flowchart illustrating the impact of maternal thyroid hormone deficiency and maternal antithyroid drug intake on fetal and neonatal neurodevelopment

**Summary of Maternal Hypothyroidism Effects Across Age Groups**

| Affected Stage | Clinical Manifestations |
| :--- | :--- |
| **Fetus** | Abortions, stillbirths, congenital anomalies, increased perinatal mortality |
| **Neonate** | Neonatal goiter, neonatal hypothyroidism, endemic mental retardation, airway obstruction (if goiter is significantly enlarged) |
| **Child/Adolescent** | Impaired mental function, [[Subclincial Hypothyroidism#Subclinical Hypothyroidism\|subclinical hypothyroidism]], retarded physical development, [[Iodine#Endemic Cretinism\|endemic cretinism]] |

**Management and Prevention**
* **Maternal Care**: Ensuring adequate iodine supplementation and achieving strict biochemical control of maternal hypothyroidism prior to conception and during pregnancy are crucial to preventing irreversible fetal brain damage.
* **Neonatal Screening**: Because the clinical signs of congenital hypothyroidism are often subtle or absent at birth, universal neonatal screening (usually by measuring TSH or T4 levels in dried blood spots) is mandatory to detect the condition early. Prompt initiation of thyroxine replacement therapy effectively prevents irreversible intellectual disability.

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
