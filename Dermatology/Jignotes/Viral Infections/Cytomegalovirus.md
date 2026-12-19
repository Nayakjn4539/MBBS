---
status: pending
tags: []
subject: Dermatology
topic: Viral Infections
up: 78
---

# Cytomegalovirus

### [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (Cytomegalovirus) Infection

Cytomegalovirus (CMV) is a medium-sized, double-stranded DNA virus belonging to the herpesvirus group. It is characterized by its ability to replicate within the cell nucleus and establish a latent, lifelong infection in the host. Although the vast majority of infected immunocompetent individuals remain asymptomatic, CMV causes significant morbidity and mortality in neonates and immunocompromised patients.

---

#### Congenital Cytomegalic Inclusion Disease

Congenital cytomegalovirus infection is the most common congenital viral infection, documented by CMV excretion in approximately 1% of newborns. 

*   **Epidemiology and Prognosis**: While 90% of infected neonates are asymptomatic, the remaining 10% develop symptomatic cytomegalic inclusion disease. Neonatal disease is markedly more severe, and sequelae are more frequent, when the mother experiences a primary CMV infection during pregnancy rather than a recurrent infection. Symptomatic cases typically present within the first 2 months of life.
*   **Systemic Manifestations**:
    *   [[Jaundice]]
    *   Hepatosplenomegaly
    *   Cerebral calcifications
    *   Microcephaly
    *   Mental retardation
    *   [[Sensorineural Deafness|Deafness]]
    *   Chorioretinitis
*   **Cutaneous Manifestations**:
    *   Secondary to [[Drug Induced Thrombocytopenia|thrombocytopenia]], affected infants often present with petechiae, [[Hemorrhagic Disorders|purpura]], and ecchymoses.
    *   **Blueberry muffin baby**: The purpuric lesions (which can be macular, papular, or nodular) frequently demonstrate extramedullary hematopoiesis (dermal erythropoiesis), producing this classic clinical appearance.
    *   A generalized vesicular eruption is a rare cutaneous finding.

> **Mnemonic for Congenital CMV:** **C-M-V**
> **C** = Cerebral calcifications / Chorioretinitis
> **M** = Microcephaly / Mental retardation / Macular purpura (Blueberry muffin baby)
> **V** = Visceral enlargement (Hepatosplenomegaly) / Volume loss (Deafness)

> [!warning] Diagram Alert
> Illustration of an infant depicting the "blueberry muffin baby" presentation with scattered nodular purpuric lesions resulting from dermal erythropoiesis

---

#### CMV in Immunocompromised Hosts 

Cytomegalovirus is particularly prevalent and severe in patients with [[acquired immunodeficiency syndrome]] ([[AIDS]]), classically occurring in advanced [[HIV  AIDS|HIV infection]] when CD4 counts fall below 50 cells/mm³. Its incidence has declined significantly in the era of [[Ritonavir|highly active antiretroviral therapy]] (HAART). 

**Systemic Involvement in AIDS**:
*   Retinitis (most common, affecting 20% of patients)
*   Colitis (15%)
*   Cholangitis
*   [[Arboviral Encephalitis|Encephalitis]]
*   Polyradiculomyopathy
*   Adrenalitis

**Cutaneous Manifestations in AIDS**:
*   CMV can occasionally present with specific skin lesions demonstrating typical cytopathic effects. However, the virus can also be found in completely normal skin in viremic AIDS patients.
*   **Co-infections**: CMV is frequently identified in association with other infectious agents, notably perianal [[herpes simplex virus]] ([[HSV Infection|HSV]]) ulcerations. Treating the primary HSV infection often resolves the CMV component without specific anti-CMV therapy.
*   **CMV Ulcerations**: The pathogenic role of CMV is best documented in painful perianal and oral ulcerations. These present as extremely painful genital ulcerations or oral ulcerations where histological examination reveals CMV neuritis at the base of the ulcer, explaining the severe pain characteristic of this presentation.
*   **Vascular complications**: CMV can induce cutaneous microangiopathy, manifesting as lower limb ischemia in HIV-infected patients.

---

#### Diagnosis

The diagnosis of cutaneous CMV infection is primarily a diagnosis of exclusion.

| Diagnostic Modality | Key Findings |
| :--- | :--- |
| **Histopathology** | Identification of typical CMV cytopathic effects (large cells with prominent intranuclear inclusions) within the lesion. Often found in the nerves at the base of severe ulcerations (CMV neuritis). |
| **Viral Culture** | Culturing of CMV from the biopsy specimen or fluid. |
| **Exclusion Criteria** | Must exclude other infectious causes (e.g., HSV); histologic evidence of other agents must be strictly negative. |

---

#### Treatment and Management

The management of CMV requires potent antiviral agents, specifically targeted against the virus, particularly in cases of severe or painful ulcerations.

*   **First-line systemics**: [[Valganciclovir]], [[foscarnet]], or [[cidofovir]] are the treatments of choice for painful CMV ulcerations and lead to dramatic pain resolution and ulcer healing. 
*   Ganciclovir and foscarnet are also heavily utilized for treating severe cytomegalovirus complications (like retinitis or colitis) in AIDS patients. 
*   **Co-infection protocol**: If CMV is found incidentally in an HSV ulceration, standard HSV therapy alone may be sufficient for clearance. If the ulcer persists after HSV treatment and CMV is identified, specific anti-CMV therapy is initiated.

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
