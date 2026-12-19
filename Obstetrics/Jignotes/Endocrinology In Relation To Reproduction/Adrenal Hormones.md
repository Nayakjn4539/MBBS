---
status: pending
tags: []
subject: Obstetrics
topic: Endocrinology In Relation To Reproduction
up: 48
---

# Adrenal Hormones

### Maternal Adrenal Gland Adaptations During Pregnancy

During pregnancy, the maternal [[Adrenal Glands - Anatomy and Physiology|Adrenal Glands]] undergo significant morphological and functional changes to support the physiological demands of the gravid state. The alterations in `Adrenal Hormones are primarily driven by the influence of the [[Placenta Functions|Placenta]], which acts as an active endocrine organ.

#### Glucocorticoids (Cortisol)

The production and circulation of [[Cortisol]] are markedly altered during pregnancy.

- **Production and Secretion:** Maternal [[Adrenocorticotropic Hormone]] (ACTH) and total serum `Cortisol` levels rise significantly throughout human pregnancy.
- **Binding Proteins:** Elevated levels of maternal [[Estrogen]] stimulate the liver to synthesize increased amounts of `Corticosteroid-binding Globulin (CBG). This leads to a massive increase in total circulating `Cortisol`, although the free (biologically active) fraction also rises.
- **Metabolic Effects:** `Cortisol` is a potent Insulin Antagonist and plays a major role in the diabetogenic state of pregnancy. It diminishes peripheral utilization of glucose and induces hepatic [[Glycogenolysis]], ensuring a continuous and rich supply of glucose to the developing fetus.

#### Mineralocorticoids (Aldosterone)

To accommodate the growing fetus and prevent hypovolemia, the maternal body undergoes massive `Plasma Volume Expansion.

- **Secretion:** The synthesis of [[Aldosterone]] by the [[Adrenal Cortex]] increases dramatically, starting from the first trimester and peaking in the third.
- **Function:** `Aldosterone` promotes sodium and water retention to counteract the natural natriuretic (sodium-wasting) effect of elevated [[Progesterone]] levels during pregnancy.

#### Adrenal Androgens

While most adrenal hormones increase, `Dehydroepiandrosterone sulfate (DHEA-S) levels display a unique pattern.

- **Serum Levels:** Maternal serum `DHEA-S levels progressively decrease over the three trimesters.
- **Mechanism:** This decline is due to a highly augmented clearance rate. The `Placenta` rapidly takes up maternal and fetal `DHEA-S` and aromatizes it to synthesize [[Placental Estrogen and Progesterone#Placental Estrogen|Placental Estrogen]].

### Normal Reference Values of Maternal Adrenal Hormones

| Hormone                 | Nonpregnant State | 1st Trimester | 2nd Trimester | 3rd Trimester |
| :---------------------- | :---------------- | :------------ | :------------ | :------------ |
| **Cortisol (μg/dL)**    | 0 – 25            | 7 – 19        | 10 – 42       | 12 – 50       |
| **Aldosterone (ng/dL)** | 2 – 9             | 6 – 104       | 9 – 104       | 15 – 101      |
| **DHEAS (μmol/L)**      | 1.3 – 6.8         | 2.0 – 16.5    | 0.9 – 7.8     | 0.8 – 6.5     |

_Note: The wide range of normal values during pregnancy reflects the profound endocrine shifts required to maintain gestation._

---

### The Fetal Adrenal Gland and the Feto-Placental Unit

The Fetal Adrenal Gland is disproportionately large and highly active, working in a functional sync with the placenta, termed the `Fetal-Placental Unit. The placenta cannot synthesize estrogens _de novo_ because it lacks specific enzymes; it relies entirely on the fetus for androgenic precursors.

#### Estrogen Biosynthesis

- The Fetal Adrenal Cortex synthesizes vast quantities of `Dehydroepiandrosterone sulfate` (DHEA-S).
- This fetal `DHEA-S` is transported to the `Placenta`, where it is desulfated and aromatized into `Estradiol and `Estriol.
- Therefore, maternal estrogen levels are directly proportional to fetal adrenal well-being.

> [!warning] Diagram Alert
> Flowchart demonstrating the Feto-Placental Unit showing the synthesis of estriol from fetal adrenal DHEA-S traversing to the placenta

#### Role in Parturition (Initiation of Labor)

- **The Endocrine Cascade:** The fetal `Hypothalamic-Pituitary-Adrenal Axis plays a critical component in normal parturition.
- Placental [[Corticotropin-Releasing Hormone]] (CRH) is released in large amounts in late pregnancy, stimulating the `Fetal Adrenal Gland`.
- The resulting surge in fetal steroid products alters the placental production of hormones, eventually transforming the `Myometrium from a quiescent state to a contractile state.

#### Clinical Correlate: Anencephaly

- In [[Anencephaly]], the fetus has an absent or hypoplastic `Adrenal Gland.
- This results in an absence of fetal `DHEA-S` production, leading to a failure of placental estrogen synthesis.
- Because the estrogen-driven parturition cascade is missing, these pregnancies classically result in Post-term Pregnancy.

---

### Adrenal Disorders Complicating Pregnancy

While physiological alterations in adrenal hormones are vital, pathological derangements can pose severe maternal and fetal risks.

- **[[Cushing Syndrome]]:** Characterized by prolonged exposure to excess `Cortisol`. It is extremely rare in pregnancy because hypercortisolism typically suppresses ovulation, but when it occurs, it significantly increases the risk of [[Preeclampsia]] and [[Diabetes Mellitus in Pregnancy|Gestational Diabetes]].
- **Addison Disease:** Adrenocortical Insufficiency is a rare complication. A critical management step involves providing stress doses of [[Hydrocortisone]] (e.g., 100 mg intravenously every 8 hours) during the stress of labor and delivery to prevent circulatory collapse and shock.
- **[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]:** A neuroendocrine tumor of the adrenal medulla causing catecholamine excess. It is a dangerous combination with pregnancy and must be urgently managed with immediate blood pressure control using an alpha-adrenergic blocker such as [[Phenoxybenzamine]].
- **[[Congenital Adrenal Hyperplasia]] (CAH):** Most commonly caused by a [[Congenital Adrenal Hyperplasia#21-Hydroxylase Deficiency|21-Hydroxylase Deficiency]] or 11-beta hydroxylase deficiency in the fetus. It leads to a diversion of the steroid pathway towards androgen overproduction, which can cause severe virilization of the female fetal genitalia. Prenatal maternal administration of [[Dexamethasone]] can suppress the fetal HPA axis and minimize this genital virilization.

### Mnemonic for Hormones Causing Insulin Resistance in Pregnancy

To remember the hormones contributing to the diabetogenic state of pregnancy (due to insulin antagonism):
**"CHEP"**

- **C**ortisol
- **H**uman Placental Lactogen (HPL) - The main contributor
- **E**strogen
- **P**rogesterone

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
