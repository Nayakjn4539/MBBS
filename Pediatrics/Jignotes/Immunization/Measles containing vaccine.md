---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 165
---

# Measles containing vaccine

### Overview of Measles Containing Vaccines (MCV)

Measles containing vaccines are vital for preventing [[measles]], a highly contagious viral disease with significant morbidity and mortality in children. Standalone `measles vaccine is no longer recommended or available for routine use; it has been completely replaced by combination vaccines to improve coverage and immunity for multiple diseases simultaneously.

The common combination formulations are:

- **`MR vaccine**: Contains `Measles` and [[Rubella]] antigens.
- **`MMR vaccine**: Contains `Measles`, [[Mumps]], and `Rubella` antigens.
- **`MMRV vaccine**: Contains `Measles`, `Mumps`, `Rubella`, and [[HSV Infection|Varicella]] antigens.

### Composition and Vaccine Strains

MCVs are `live-attenuated vaccines that provide lifelong immunity.

- **Measles component**: Typically contains the `Edmonston-Zagreb strain (1,000 TCID50).
- **Mumps component**: Usually `L-Zagreb strain (5,000 TCID50).
- **Rubella component**: Usually `Wistar RA 27/3 strain (1,000 TCID50).
- **Varicella component** (if MMRV): `Oka strain.

### Administration, Dosage, and Storage

- **Dose**: 0.5 mL.
- **Route**: `Subcutaneous injection. It is primarily given in the right upper arm or the anterolateral thigh.
- **Diluent**: Lyophilized powder that must be reconstituted with a specific liquid `diluent (sterile water).
- **Time Limit**: The vaccine must be used strictly within 4 hours of reconstitution. All opened vials must be discarded at the end of each immunization session.
- **Storage**: Maintained strictly in the `cold chain between 2–8°C. The vaccine is highly light-sensitive and heat-sensitive.

> [!warning] Diagram Alert
> Flowchart depicting the reconstitution process of MCV, strict 4-hour usage window, and correct subcutaneous administration technique

### Immunization Schedules

The schedules for [[measles vaccination]] differ slightly between national guidelines and pediatric association recommendations.

| Parameter                | [[National Immunization Schedule]] (NIS) | `Indian Academy of Pediatrics (IAP) |
| :----------------------- | :--------------------------------------- | :---------------------------------- |
| **Vaccine Used**         | `MR vaccine`                             | `MMR vaccine` / `MMRV vaccine`      |
| **First Dose**           | 9–12 months                              | 9 months                            |
| **Second Dose**          | 16–24 months                             | 15 months                           |
| **Booster / Third Dose** | Not routinely scheduled                  | 4–6 years (Can use `MMRV vaccine`)  |

**Special Considerations in Scheduling:**

- **High-Risk / Outbreak Scenarios**: In exceptional situations (e.g., refugee camps, disaster areas) where measles morbidity/mortality before 9 months is high (>15%), an extra dose of `measles vaccine` is given at 6 months of age, followed by the routine scheduled dose as soon as possible after 9 months.
- **`MR Campaign**: Targets all children from 9 months to 15 years to receive an additional dose of `MR vaccine` irrespective of their previous vaccination status, aiming to build `herd immunity (at least 95% coverage) to eliminate measles and control [[Congenital Rubella Syndrome]].

### Co-administration with Vitamin A

Administering [[Vitamin A]] alongside MCV is a highly cost-effective strategy to prevent [[Vitamin A#Vitamin A Deficiency|Vitamin A deficiency]] and substantially reduce measles-related mortality (by up to 50%).

- **At 9 months**: 100,000 IU (1 lakh IU) given with the first MCV dose.
- **At 16-24 months**: 200,000 IU (2 lakh IU) given with the second MCV dose (DPT booster contact).

### Adverse Events Following Immunization (AEFI)

- **Mild / Expected**: A mild measles-like illness (fever and mild measles rash) may occur approximately 7 days after vaccination and last for 1–3 days. This indicates the vaccine is working and can be managed with [[paracetamol]].
- **Local Reactions**: Local site redness, low-grade fever, and occasionally parotid swelling or `arthralgia.
- **Severe (Rare)**: [[Anaphylaxis]], [[Drug Induced Thrombocytopenia|thrombocytopenia]].
- **Immunization Error-Related**: [[Toxic Shock Syndrome]] (TSS). This severe complication presents with fever, generalized scarlatiniform erythema, vomiting, and shock, usually resulting from [[Staphylococcus aureus]] contamination due to unsterile needles or using the vaccine vial >4 hours after reconstitution.

### Contraindications and Precautions

- **Absolute Contraindications**:
  - Severe `immunocompromised host (e.g., symptomatic [[HIV  AIDS|HIV infection]] with CD4 < 15%).
  - `Pregnancy.
  - History of `anaphylactic reaction to a previous dose.
- **Precautions & Delays**:
  - High-grade fever (>102°F) or serious acute illness (delay vaccination until recovery).
  - **Recent Blood Products**: Delay the vaccine for 3–11 months after the administration of [[Immunoglobulins|intravenous immunoglobulin]] (IVIG), whole blood, or blood products.
  - **Steroid Therapy**: Avoid vaccination for at least 1 month if the child has been on high-dose systemic [[Topical and Systemic Corticosteroids|corticosteroids]] (>14 days of [[prednisolone]] at 2 mg/kg or equivalent).

### Post-Exposure Prophylaxis

If an unimmunized child is exposed to a confirmed case of `measles`:

- **6–12 months**: Give the vaccine within 72 hours of exposure.
- **>12 months (unimmunized)**: Give `MMR vaccine` within 72 hours.
- **Immunocompromised child**: Give 0.5 mL/kg of `human normal immunoglobulin IM, irrespective of their prior immune status.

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
