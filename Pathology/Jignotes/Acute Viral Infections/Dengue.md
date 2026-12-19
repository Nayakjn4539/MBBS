---
status: pending
tags: []
subject: Pathology
topic: Acute Viral Infections
up: 267
---

# Dengue

### Dengue Virus Infection 

[[Dengue fever]] is an acute, mosquito-borne viral infection that is highly prevalent in tropical and subtropical regions, particularly in Southeast Asia. The disease is transmitted primarily by the bite of the day-biting Aedes aegypti mosquito. 

#### Etiology and Virology
*   **Causative Agent**: [[Dengue virus]] (DENV), a spherical, single-stranded RNA virus belonging to the genus [[Dengue|Flavivirus]]. 
*   **Serotypes**: There are four distinct serotypes: DEN-1, DEN-2, DEN-3, and DEN-4. 
*   **Viral Structure**: The viral genome encodes three structural glycoproteins (capsid, membrane, and envelope) and seven nonstructural proteins, including the clinically important NS1 antigen. 
*   **Immunity**: Infection with one serotype confers complete, lifelong immunity against that specific type, but only partial and short-term immunity against the other serotypes. 

#### Pathogenesis
The severity of the disease ranges from a self-limiting fever to life-threatening hemorrhagic complications and shock. 
*   **Antibody-Dependent Enhancement (ADE)**: Severe forms of the disease usually occur in individuals previously infected with one strain who become re-infected with a different serotype. Pre-existing, non-neutralizing antibodies bind to the new virus and facilitate its entry into [[monocytes]] and [[macrophages]], enhancing viral replication. 
*   **Capillary Leak Syndrome**: A massive pathogenic cytokine response following extensive T-cell activation leads to severe endothelial damage and plasma capillary leakage. 
*   **Coagulopathy and Thrombocytopenia**: Disseminated intravascular coagulation (DIC) and [[Drug Induced Thrombocytopenia|thrombocytopenia]] develop. The destruction of [[platelets]] is immune-mediated, resulting from a cross-reaction between viral antigens and IgM antibodies. 

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of dengue virus from mosquito bite to antibody-dependent enhancement and resulting capillary leak syndrome and DIC

#### Clinical Classifications and Manifestations

**1. Classic Dengue Fever (DF)**
*   Also known as "breakbone fever" due to severe myalgias and joint pains.
*   Characterized by fever, severe headache, macular rash, nausea, vomiting, and altered mental state.

**2. Dengue Hemorrhagic Fever (DHF)**
A severe form of the disease requiring four specific manifestations for diagnosis:
*   **Fever**
*   **Hemorrhagic manifestations**: Positive tourniquet test (capillary fragility test), petechiae, [[Hemorrhagic Disorders|purpura]], ecchymoses, or mucosal bleeding.
*   **Excessive capillary permeability**: Manifested by hemoconcentration and a rising hematocrit.
*   **Thrombocytopenia**: Platelet count dropping below 100,000/µL.

**3. Dengue Shock Syndrome (DSS)**
*   The most severe form of DHF, characterized by the four criteria above alongside profound evidence of circulatory failure, including rapid and weak pulse, profound [[Postural Hypotension|hypotension]], and cold, clammy skin. 

*Mnemonic for DHF Criteria: **F**ever, **H**emorrhage, **E**xtravasation (capillary leak/rising hematocrit), **T**hrombocytopenia (FHET).*

#### Pathology and Morphology (Autopsy Findings)
In fatal cases of severe dengue, widespread hemorrhages and organ failure are observed.
*   **Liver**: Hepatomegaly with hepatic necrosis involving [[Bilirubin Metabolism|hepatocytes]] and [[Kupffer cells]]; marked mononuclear infiltrates. In children, the hepatic changes may resemble Reye's syndrome. 
*   **Lungs**: Diffuse alveolar damage characterized by septal thickening, [[Hemodynamic Pulmonary Edema|pulmonary edema]], and hyaline membrane formation.
*   **Brain**: Intracranial hemorrhages, severe [[cerebral edema]], and dengue encephalitis.
*   **Kidneys**: Petechial hemorrhages and pathological features of [[acute renal failure]]. 
*   **Muscles and Joints**: Prominent perivascular mononuclear cell infiltrates.

#### Laboratory Diagnosis
A comprehensive approach combining hematology, biochemistry, and virology is required to confirm the diagnosis.

| Category | Diagnostic Findings |
| :--- | :--- |
| **Hematology** | Progressive fall in platelet count and progressive rise in hematocrit (due to hemoconcentration).<br>[[Leukopenia]] with relative lymphocytosis.<br>Peripheral smear shows atypical lymphocytes (large cells with coarse nuclear chromatin and deeply basophilic, abundant cytoplasm). |
| **Biochemistry** | Elevated serum transaminases (ALT and AST) indicating hepatic injury. |
| **Direct Methods** *(Before day 5 of illness)* | Detection of NS1 antigen via ELISA or rapid immunochromatographic test.<br>Detection of viral RNA by [[Dengue\|RT-PCR]].<br>Isolation of virus in cell culture (difficult and time-consuming). |
| **Indirect Methods** *(After day 5 of illness)* | Serologic tests for IgM antibodies and IgG antibodies using hemagglutination inhibition test or MAC-ELISA.<br>Confirmed by seroconversion in paired acute and convalescent sera, or a four-fold rise in IgG titer. |

**Bedside Screening**: The tourniquet test (capillary fragility test) is an exceptionally useful basic clinical screening tool in resource-poor endemic countries to assess bleeding tendency early in the disease course.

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
