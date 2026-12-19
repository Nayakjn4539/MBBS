---
status: Done
tags: []
subject:
topic: Neonatal varicella
up: 39.1
Date: 2026-02-05
Time: 19:35
---
# **Neonatal Varicella**

Neonatal varicella refers to chickenpox infection occurring within the first 28 days of life. The severity and clinical presentation depend heavily on the **timing of maternal infection** relative to delivery.

**Types of Infection based on Timing**

1. **Congenital Varicella Syndrome (Fetal Varicella)**
    
    - **Timing:** Occurs when the mother gets infected during the **first 20 weeks** of gestation (First Trimester is most threatening).
    - **Risk:** Approximately 2% risk to the fetus.
    - **Clinical Features (The Stigmata):**
        - **Skin:** Cicatrix (zig-zag scarring) in a dermatomal distribution.
        - **Limbs:** Hypoplasia or atrophy of extremities.
        - **CNS:** Microcephaly, cortical atrophy, mental retardation.
        - **Eyes:** Chorioretinitis, cataracts, microphthalmia.
        - **Autonomic:** Dysfunction of bowel/bladder sphincters.
2. **Perinatal (Neonatal) Varicella**
    
    - **Timing:** Maternal infection occurs late in pregnancy (near delivery).
    - **Scenario A: Maternal rash onset >5 days before delivery:**
        - Maternal IgG antibodies have time to cross the placenta.
        - The newborn usually develops **mild** disease.
    - **Scenario B: Maternal rash onset <5 days before delivery to 2 days after delivery:**
        - **CRITICAL PERIOD.**
        - The baby is exposed to the virus (viremia) but **maternal antibodies have NOT yet formed/crossed the placenta**.
        - Result: **Disseminated/Fulminant Varicella.**
        - **Mortality:** Up to 30% if untreated.

**Clinical Features of Neonatal Varicella**

- **Rash:** Centripetal, pleomorphic (different stages: macules, papules, vesicles, crusts), "dew-drop on a rose petal" appearance.
- **Progressive Varicella:** Severe hemorrhage (varicella haemorrhagica), coagulopathy, and continued development of lesions.
- **Complications:**
    - **Pneumonia:** Most common complication in neonates and a frequent cause of death.
    - **Encephalitis/Meningitis:** Rare but serious.
    - **Visceral involvement:** Hepatitis, disseminated intravascular coagulation (DIC).

**Diagnosis**

- **Clinical:** Characteristic rash history in mother.
- **PCR:** Most sensitive; detects VZV DNA in vesicle fluid or blood.
- **Tzanck Smear:** Shows multinucleated giant cells (less sensitive).
- **Serology:** IgM indicates recent infection; IgG indicates immunity/maternal transfer.

**Management**

**A. Treatment of Active Disease**

- **Antiviral:** [[Acyclovir]] (IV) is the drug of choice.
    - Dose: 20 mg/kg/dose every 8 hours.
- **Supportive Care:** Hydration, hygiene to prevent secondary bacterial infection.
- **Note:** Antiviral treatment is generally _not_ indicated for infants born with _Congenital Varicella Syndrome_ (stigmata are sequelae of past infection, not active viral replication).

**B. Prevention (Post-Exposure Prophylaxis)**

- **Indication:** Newborns whose mothers develop varicella rash **5 days before to 2 days after delivery**.
- **Agent:** Varicella-Zoster Immunoglobulin (VZIG).
- **Timing:** Administer as soon as possible, ideally within **72-96 hours** of birth/exposure.
- **Dose:** 12.5 units/kg IM (or 1 vial).
- **Isolation:** The neonate should be isolated from the mother if she has active lesions (until crusted) to prevent further viral load exposure, though VZIG is still required.

**Mnemonics**

**Features of Congenital Varicella Syndrome:** **SCAR**

- **S** - **S**kin scarring (Cicatrix)
- **C** - **C**NS defects (Microcephaly, Seizures) / **C**ataracts
- **A** - **A**trophy of limbs (Hypoplasia)
- **R** - **R**etinal defects (Chorioretinitis)

**Clinical Relevance**

- **Shingles Risk:** Infants infected in utero or early infancy have a higher risk of developing Herpes Zoster (Shingles) early in life due to latency of the virus.
- **Breastfeeding:** Not contraindicated if mother is treated and lesions are covered, _unless_ there are lesions on the breast. However, in the high-risk window (5 days before to 2 days after), separation is often advised until mother is non-infectious.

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
