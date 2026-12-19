---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 177
---
# Teratogenicity

### Definition and Overview
Teratogenesis refers to the production of developmental abnormalities in a growing embryo or fetus due to exposure to certain chemical, physical, or infectious agents. The agents that cause these defects are known as teratogens. The scientific study of these congenital malformations is called [[teratology]]. 

Nearly 3% of all live-born infants present with major [[congenital anomalies]] at birth, and another 3% are diagnosed later in life. These anomalies account for approximately 20% of infant deaths. 

### General Principles of Teratogen Action
The mode of action and the severity of damage caused by teratogens depend on several critical factors:

1. **Stage of Embryonic Development (Timing)**:
   * **Pre-differentiation Period (First 2 weeks)**: Exposure before the differentiation of germ layers often leads to drastic effects, typically resulting in the death of the embryo.
   * **Period of Organogenesis (3rd to 8th weeks)**: This is the critical period of development where organ systems are established. The embryo is most susceptible to teratogens during this window, and most major structural anomalies are produced here. Mothers are often unaware of their pregnancy during this stage, making accidental exposure common.
   * **Fetal Period (9th week to birth)**: Teratogenic influences are generally much less severe, typically affecting physiological functions or causing restricted growth rather than major structural defects. 
2. **Genetic and Metabolic Influences**: Susceptibility to a teratogen is highly dependent on the genotype of the fetus. A fetus of one genotype may be severely affected, while another remains unharmed by the exact same exposure.
3. **Placental Transfer**: Most drugs are small, lipophilic molecules that can easily cross the placental barrier beginning around postmenstrual week 6.

> [!warning] Diagram Alert
> flowchart showing the critical periods of human development and varying susceptibility to teratogens across embryonic and fetal stages

---

### Classification of Teratogens

#### 1. Environmental Teratogens (Drugs and Chemicals)
Various pharmacological agents and recreational drugs are highly teratogenic. 
| Agent | Teratogenic Effects / Associated Conditions |
| :--- | :--- |
| **[[Thalidomide]]** | Causes absence or severe shortening of limbs known as amelia or phocomelia. |
| **Alcohol** | High doses can cause holoprosencephaly (fusion of lateral ventricles, hypertelorism) and fetal alcohol syndrome. |
| **Tobacco smoke** | Strongly associated with restricted fetal growth. |
| **[[Cocaine]]** | Exerts severe teratogenic effects depending on gestational age and dose. |
| **[[Heroin]]** | Leads to severe fetal addiction and subsequent withdrawal. |
| **Prescription Medications** | Includes anticancer drugs, antiepileptic drugs, and [[antimalarial drugs]]. |

#### 2. Infectious Agents
Infections during pregnancy can cross the [[placenta]] and cause devastating fetal anomalies. These are classically grouped under the **TORCH** acronym.

**Mnemonic: TORCH Infections**
* **T** - **[[Toxoplasmosis]]**
* **O** - **Others** (includes [[Syphilis]], [[Listeriosis]], Papilloma virus)
* **R** - **[[Rubella virus]]**
* **C** - **[[Cytomegalovirus]]** (CMV)
* **H** - **[[Herpes simplex virus]]** (HSV)

#### 3. Physical Agents
* **Ionizing Radiation**: Exposure to X-rays and radioactive substances (like Iodine-131) during pregnancy can drastically alter cellular division and DNA. 
* **[[Hyperthermia]]**: An increase in maternal body temperature (due to severe fever or prolonged hot water baths) is strongly teratogenic. It can lead to mental retardation, cleft lip, cleft palate, limb deficiency, spina bifida, and [[anencephaly]]. 

#### 4. Maternal Metabolic and Endocrine Factors
* **Maternal Diabetes**: Uncontrolled diabetes in the mother is a major risk factor. It is particularly associated with caudal dysgenesis (also known as sirenomelia), where a deficiency of mesoderm in the caudal part of the embryo causes fused lower limbs, imperforate anus, and severe renal, genital, and vertebral anomalies.
* **Oxygen Availability**: Both [[hypoxia]] (insufficient oxygen) and hyperoxia (excessive oxygen) are harmful. Excessive oxygen exposure, especially in premature neonates, leads to retrolental fibroplasia. 

---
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
