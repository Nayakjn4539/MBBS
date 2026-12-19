---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Metabolism
up: 461
---

# Phenylketonuria

### Phenylketonuria (PKU)

**Definition and Genetics**
Phenylketonuria is an autosomal recessive [[Inborn errors of metabolism|inborn error of metabolism]] affecting amino acid metabolism. 
* It is caused by the deficiency of the hepatic enzyme [[phenylalanine hydroxylase]] (PAH), which is required to convert the essential amino acid [[phenylalanine]] into [[tyrosine]]. 
* The gene for phenylalanine hydroxylase is located on chromosome 12. 
* The incidence of the "classical" form of phenylketonuria is approximately 1 in 12,000 births. 

**Pathophysiology**
The absence or deficiency of phenylalanine hydroxylase leads to a metabolic block.
* **Accumulation of Toxins:** Phenylalanine accumulates in the blood and tissues and is diverted into an alternative metabolic pathway, being transaminated to form toxic phenylketones such as phenylpyruvic acid, phenyllactic acid, and phenylacetic acid. The accumulation of these toxic metabolites causes irreversible brain injury and neurotoxicity if left untreated.
* **Deficiency of Products:** Decreased synthesis of tyrosine results in deficient production of [[melanin]] (causing hypopigmentation of hair, skin, and eyes) and vital neurotransmitters like [[Dopamine Precursor - Levodopa\|dopamine]], adrenaline, and [[Norepinephrine|noradrenaline]]. 
* **Variant Form (Cofactor Deficiency):** Approximately 1% of hyperphenylalaninemia cases occur due to a defect in the synthesis or recycling of tetrahydrobiopterin (BH4), which is an essential cofactor for phenylalanine hydroxylase. This variant causes progressive neurological deterioration despite dietary control.

> [!warning] Diagram Alert
> flowchart showing the metabolic block in phenylketonuria where phenylalanine conversion to tyrosine is inhibited due to phenylalanine hydroxylase deficiency, leading to alternate pathway accumulation of phenylketones

**Clinical Features**
Infants homozygous for the trait are physically and neurologically normal at birth because the maternal enzyme system clears the excess phenylalanine during fetal life. Brain damage and clinical features develop only after the infant begins to ingest phenylalanine from breast milk or formula feeds.

* **Neurological and Psychiatric:** Profound, irreversible [[Somatotropes|intellectual disability]] (IQ often 30 or lower in untreated cases), [[seizures]] or convulsions, [[Congenital Toxoplasmosis\|microcephaly]], spasticity, hypertonia (accentuated tendon reflexes), [[athetosis]], and tremors.
* **Behavioral:** Psychotic features, severe hyperactivity, abnormal posturing, lack of interest in people, and repetitive movements (e.g., head-banging or rocking).
* **Dermatological:** Hypopigmentation manifesting as blonde/fair hair, blue eyes, and fair skin. [[Acute Eczematous Dermatitis|Eczema]] is also frequently troublesome.
* **Metabolic Sign:** A characteristic "musty" or "mouse-like" odor in the urine and sweat, which is caused by the excretion of phenylacetic acid.

**Easy to Remember Mnemonic for PKU Clinical Features:**
**M.U.S.T.Y.**
* **M**ental retardation / Microcephaly
* **U**npigmented skin, hair, and eyes (blonde hair, blue eyes)
* **S**eizures and Spasticity
* **T**remors / Tone increased (Hypertonia)
* **Y**ucky musty urine odor

**Diagnosis and Investigations**

| Diagnostic Modality | Key Findings and Features |
| :--- | :--- |
| **[[Examination of the Newborn#Newborn Screening\|Newborn Screening]]** | Performed between 2 to 5 days (or 5 to 9 days) of age once the infant is established on feeds. Initially done using the Guthrie bacterial inhibition test; now largely replaced by tandem mass spectrometry (MS/MS) and chromatography. |
| **Blood Biochemistry** | Diagnostic when plasma phenylalanine concentration is > 120 Âµmol/L (2 mg/dL) combined with a highly elevated phenylalanine to tyrosine ratio (>3). Classical untreated PKU often shows levels > 600 Âµmol/L or even > 1200 Âµmol/L. |
| **Urine Tests** | Addition of 5-10% aqueous ferric chloride to acidified urine rapidly develops a green color due to the presence of phenylpyruvic acid. The *Phenistix* test on a wet napkin yields a similar green color. |
| **Molecular/Genetic Testing** | DNA analysis and molecular genetic testing can confirm specific mutations in the PAH gene. |
| **Cofactor Testing** | Total blood biopterin levels should be screened to rule out tetrahydrobiopterin defects. |

**Management**
Early diagnosis and intervention are critical to prevent irreversible mental retardation.

1. **Dietary Management:**
   * Immediate initiation of a very low-protein diet restricting phenylalanine intake. 
   * As phenylalanine is an essential amino acid, small amounts must be provided as "exchanges" to support normal growth and development. 
   * Use of a phenylalanine-free medical formula or specific amino acid mixtures to meet nutritional requirements.
   * The target plasma phenylalanine concentration is 120-360 Âµmol/L (2-6 mg/dL) for children up to 12 years of age.
   * Dietary restriction should ideally be continued for life to prevent subtle neurocognitive decline and abnormal myelin structure.
   * Vitamin and mineral supplements are essential to prevent micronutrient deficiencies resulting from the synthetic diet.
2. **Pharmacological Therapy:**
   * A trial of sapropterin (synthetic tetrahydrobiopterin) at a dose of 10-20 mg/kg/day is recommended for patients who show tetrahydrobiopterin responsiveness. 
   * Patients with a primary BH4 synthesis defect require lifelong supplementation with tetrahydrobiopterin, [[Dopamine Precursor - Levodopa|L-DOPA]], and L-5-hydroxytryptophan combined with a peripheral decarboxylase inhibitor.

**Maternal Phenylketonuria**
Women with PKU who become pregnant pose a severe teratogenic risk to the fetus if their diet is not strictly controlled. 
* High maternal phenylalanine crosses the placenta and is highly toxic to the developing fetus.
* Manifestations in the offspring include mental retardation, microcephaly, [[congenital heart disease]], severe intrauterine growth retardation (IUGR), and spastic quadriplegia.
* **Management:** Strict adherence to a low-phenylalanine diet with tyrosine supplementation must begin *prior to conception* and continue throughout pregnancy. Maternal plasma phenylalanine must be maintained tightly between 60 and 250 Âµmol/L to prevent congenital anomalies.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
