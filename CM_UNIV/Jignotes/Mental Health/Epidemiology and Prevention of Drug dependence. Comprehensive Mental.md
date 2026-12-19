---
status: pending
tags: []
subject: Community medicine
topic: Mental Health
up: 549
---

# Epidemiology and Prevention of Drug dependence. Comprehensive Mental

### **Epidemiology and Prevention of Drug Dependence**

**Definition and Diagnostic Criteria**
Drug addiction is defined as a state of periodic or chronic intoxication that is detrimental to both the individual and society, produced by the repeated intake of a habit-forming drug. To classify a person as a drug addict, the following three criteria must be satisfied:
1. **Psychological Dependence:** An overpowering desire or compulsion to take the drug and obtain it by any means.
2. **Physical Dependence:** When the drug is abruptly withdrawn, the patient exhibits "withdrawal symptoms" (e.g., irrational and violent behavior, nausea, diarrhea, tremors, and watering of eyes and nose).
3. **Development of Tolerance:** The tendency to continuously increase the dose of the drug to achieve the desired effect.

> [!warning] Diagram Alert
> Flowchart illustrating the cycle of drug dependence from initial use to psychological/physical dependence, tolerance, withdrawal, and relapse

**Epidemiological Determinants**

| **Factor** | **Key Determinants** |
| :--- | :--- |
| **Agent Factors** | Dependence-producing psychoactive drugs including Alcohol, Opioids (Heroin, Morphine), Cannabinoids, Sedatives/hypnotics, Cocaine, Stimulants (Amphetamines), Hallucinogens (LSD), Tobacco, and Volatile solvents. |
| **Host Factors** | Common among adolescents and young adults. Motives include a natural tendency to experiment, curiosity, desire for pleasure, need for self-knowledge, or as an escape phenomenon from tension and frustration. Personal handicaps and psychological maladjustment are also strong drivers. |
| **Environmental Factors** | Urbanization, industrialization, broken homes, indifferent parents, relaxed parental control, peer pressure, and unemployment. Areas with high rates of crime, presence of drug-using gangs, and certain occupations (tourism, drug production/sale) heavily contribute to the risk. |

> **Mnemonic for Environmental Risk Factors of Drug Abuse: "BAD CROWD"**
> **B**roken homes
> **A**lienation from family
> **D**elinquent gangs in the area
> **C**rime-prone areas
> **R**elaxed parental control
> **O**ccupations at high risk (e.g., tourism)
> **W**idespread unemployment
> **D**ropouts (leaving school early)

**Symptoms of Drug Addiction**
*   Loss of interest in sports, studies, and daily routine.
*   Loss of appetite and body weight.
*   Unsteady gait, clumsy movements, and slurred speech.
*   Fresh, numerous injection marks on the body and blood stains on clothes.
*   Changing mood, temper tantrums, acute anxiety, and profound depression.

**Prevention and Control Strategies**
1. **Legal Approach:** Stricter enforcement of laws like the *Narcotic Drugs and Psychotropic Substances (NDPS) Act, 1985*. Under this act, producing, manufacturing, or selling narcotic drugs is punishable with 10–20 years of imprisonment and a fine of 1–2 lakh rupees. 
2. **Educational Approach:** Implementation of public information campaigns on electronic media and health education programs for school children. The message should provide specific advice, come from a credible source, and be clear and unambiguous.
3. **Community Approach:** Providing alternative activities to prevent youth from drifting into the drug-taking subculture. Establishing teen centers for athletics, sports, music, and artistic activities brings preventive action directly to the community level.
4. **Treatment and Rehabilitation:** 
   *   Identification and motivation of drug addicts for detoxification.
   *   Detoxification requiring hospitalization.
   *   Post-detoxification counseling and psychotherapy (with home and clinic visits).
   *   Rehabilitation via vocational training and sheltered work opportunities to prevent the extremely high rates of relapse.

*Clinical Relevance:* Primary care physicians must look out for the triad of unexplainable behavioral changes, physiological decline (weight loss, tremors), and specific signs (needle marks, pupil changes). Recognizing these early allows for prompt detoxification and referral to rehabilitation centers before irreversible neurological or social damage occurs.

---

### **Comprehensive Mental Health Program**

**Concept and Philosophy**
Mental health is not merely the absence of mental illness, but a state of well-being where an individual realizes their own abilities, copes with normal life stresses, works productively, and contributes to their community. The philosophy of the Comprehensive Mental Health Program is based on the current medical consensus that **95% of psychiatric cases can be treated with or without hospitalization close to their homes**. Therefore, the modern trend is the full integration of psychiatric services with the general primary health care system.

**Essential Elements of the Comprehensive Program**
A well-rounded community mental health program includes all community facilities pertinent to the prevention, treatment, and rehabilitation of mental illnesses. It consists of the following 9 essential elements:
1.  **In-patient services:** For acute exacerbations requiring immediate admission.
2.  **Out-patient services (OPD):** For early detection, routine treatment, and follow-up.
3.  **Partial hospitalization:** Day-care programs for patients to receive structured therapy while maintaining community ties.
4.  **Emergency services:** Round-the-clock psychiatric crisis intervention.
5.  **Diagnostic services:** Psychological and clinical evaluation tools.
6.  **Pre-care and After-care services:** Including foster home placement, halfway homes, and home visiting by psychiatric social workers.
7.  **Educational services:** Public education to eradicate the stigmatization of mentally ill patients.
8.  **Training:** Upgrading the psychiatric skills of primary health care physicians and paramedical personnel.
9.  **Research and Evaluation:** To provide valuable data on community mental health for future planning.

**Integration with the National Mental Health Programme (NMHP)**
The Government of India launched the NMHP in 1982 to integrate these comprehensive elements nationwide.
*   **Objectives:** To ensure the availability and accessibility of minimum mental health care for all, encourage the application of mental health knowledge in general health care, and promote community participation.
*   **Strategies:** 
    *   Integration of mental health with primary health care (PHC).
    *   Provision of tertiary care institutions for severe disorders.
    *   Eradicating stigmatization and protecting human rights through regulatory bodies like the Central and State Mental Health Authorities.

*Clinical Relevance:* General duty medical officers at Primary Health Centers (PHCs) are now trained under the District Mental Health Programme to diagnose and treat common mental disorders like psychosis, depression, anxiety, and epilepsy. This decentralization helps in bypassing the social stigma of visiting "mental asylums" and dramatically reduces the treatment gap in rural areas.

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
