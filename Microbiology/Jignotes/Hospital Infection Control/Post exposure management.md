---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 455
---
# Post exposure management

### Post Exposure Management ([[Needle Stick Injury]])

Occupational exposure to blood-borne pathogens is a significant risk for healthcare workers (HCWs). Proper and timely post-exposure management is a crucial component of Hospital Infection Control and [[Standard Precautions]].

#### Risk of Transmission Following Occupational Exposure
The risk of transmission of blood-borne viruses (BBVs) following a percutaneous needle stick injury from a known positive source follows the "Rule of 3s":
*   **Hepatitis B virus (HBV)**: ~30%
*   **[[Hepatitis C|Hepatitis C virus]] (HCV)**: ~3%
*   **[[Human Immunodeficiency Virus]] (HIV)**: ~0.3%
*   **Decreasing order of risk**: **HBV > HCV > HIV**

#### Potentially Infectious Materials
*   **High Risk (Infectious)**: [[Blood]], semen, vaginal secretions, [[cerebrospinal fluid]] (CSF), synovial fluid, [[pleural fluid]], pericardial fluid, [[amniotic fluid]], and pus.
*   **Low Risk (Non-infectious unless visibly bloody)**: Saliva, sputum, [[sweat]], tears, urine, feces, and vomitus.

---

### Sequence of Steps to be Followed After Accidental Exposure

1.  **First Aid** 
2.  **Reach to Nodal Center** (Try to get the report of source status)
3.  **Take First Dose of PEP** (for HIV)
4.  **Testing of Source and HCW Status** (for BBVs)
5.  **Prophylactic Treatment** (Full course for HIV and HBV)

#### 1. Immediate First Aid Management
*   **Percutaneous/Puncture wound**: Wash the wound immediately with soap and water for at least 15 minutes. 
*   **Mucosal exposure** (e.g., eye splash): Flush the exposed area thoroughly with copious amounts of water or normal saline.
*   *Contraindications*: **Do not** scrub, squeeze, or suck the wound. **Do not** apply harsh antiseptics (like alcohol or bleach) forcefully into the wound.

> [!warning] Diagram Alert
> Flowchart detailing the immediate first aid steps and reporting sequence following a needle stick injury in a healthcare setting

---

### Risk Assessment for Human Immunodeficiency Virus (HIV)

Assessment is based on the severity of the exposure (**Exposure Code**) and the HIV status of the source (**HIV Status Code**).

**Step A: Determine the Exposure Code (EC)**
*   **EC 1 (Mild)**: Mucous membrane or non-intact skin exposure with small volumes or short duration.
*   **EC 2 (Moderate)**: Mucous membrane or non-intact skin exposure with large volumes/splashes for a long duration, or a percutaneous exposure with a solid needle.
*   **EC 3 (Severe)**: Percutaneous exposure with a large volume, a hollow-bore needle, or a deep puncture.

**Step B: Determine the HIV Status Code (HIV SC)**
*   **HIV SC 1**: Source is HIV positive with a low viral load (asymptomatic or low titer).
*   **HIV SC 2**: Source is HIV positive with a high viral load (advanced [[Acquired Immunodeficiency Syndrome|AIDS]], primary HIV infection, or high titer).
*   **HIV SC Unknown**: Source HIV status is completely unknown.

---

### [[Measles containing vaccine#Post-Exposure Prophylaxis|Post-Exposure Prophylaxis]] (PEP) for HIV

**Timing**: PEP should be initiated immediately, ideally within **2 hours** of exposure, and generally not later than **72 hours**.
**Duration**: A complete course of antiretroviral therapy (ART) for PEP lasts for **28 days**.

#### NACO Guidelines for HIV PEP Regimens
Recent [[HIV  AIDS\|National AIDS Control Organisation]] (NACO) guidelines recommend a universal highly active regimen for all eligible exposures.

| Regimen Type | Drugs Included | Indication |
| :--- | :--- | :--- |
| **Current Preferred Regimen (Marrow/NACO)** | **[[Tenofovir]] + [[Lamivudine]] + [[Dolutegravir]] (TLD)** | Universal standard for adult HCWs. |
| **Classic Basic Regimen** | 2 [[Nucleoside reverse transcriptase inhibitors]] (NRTIs):<br> **[[Zidovudine]]** + **Lamivudine** | Mild to moderate exposures (EC1/EC2 with SC1/Unknown). |
| **Classic Expanded Regimen** | Basic Regimen + 1 Protease Inhibitor (PI):<br> **[[Indinavir]]** or **[[Nelfinavir]]** | Severe exposures (EC2/EC3 with SC2). |

---

### Post-Exposure Prophylaxis for Hepatitis B virus (HBV)

HBV PEP depends strictly on the vaccination status of the healthcare worker and their Anti-HBs antibody titer.

| HCW Vaccination Status | Anti-HBs Titer | Management Recommended |
| :--- | :--- | :--- |
| **Vaccinated** (Complete 3 doses) | > 10 IU/mL (Protective) | **No treatment needed.** |
| **Vaccinated** (Complete 3 doses) | < 10 IU/mL (Non-protective) | Administer **Hepatitis B Immune Globulin (HBIG)** immediately + 1 booster dose of **[[Hepatitis B vaccine]]**. |
| **Unvaccinated** or Incomplete | Not applicable | Administer **Hepatitis B Immune Globulin (HBIG)** + Full 3-dose course of **Hepatitis B vaccine** (0, 1, 6 months). |

*Note: Hepatitis B Immune Globulin (HBIG) provides immediate [[passive immunity]] and should ideally be given within 6 hours, maximum up to 48 hours.*

---

### Management for Hepatitis C virus (HCV)

*   **Prophylaxis**: Currently, there is **no effective vaccine** and **no recommended PEP** (immunoglobulin or antivirals) for HCV.
*   **Management**: Monitor the HCW for seroconversion. Perform baseline HCV RNA and Anti-HCV antibodies testing, and repeat testing during follow-up. If infection occurs, standard direct-acting antivirals (DAAs) like [[Sofosbuvir]] + [[Velpatasvir]] can be initiated early.

---

### Follow-Up and Monitoring

Follow-up testing is mandatory to monitor for seroconversion and drug toxicity (if on HIV PEP).
*   **Baseline**: At the time of exposure (HIV, HBV, HCV).
*   **6 Weeks**: Repeat HIV and HCV testing.
*   **3 Months**: Repeat HIV and HCV testing.
*   **6 Months**: Repeat HIV, HBV, and HCV testing.
*   **1 Year**: Final HIV testing (especially if HCV co-infection is suspected, as it can delay HIV seroconversion).

> **Mnemonic for Follow-up Schedule:**
> **B**e **6** **W**eeks, **3** **M**onths, **6** **M**onths, **1** **Y**ear
> (*Baseline, 6W, 3M, 6M, 1Y*)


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
