---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 356
---

# Complement Fixation Tests

### **Complement Fixation Test (CFT)**

The Complement Fixation Test is a classical and highly versatile serological test used to detect the presence of specific [[Antibody]] or antigens in a patient's serum. It relies on the principle that an antigen-antibody complex will bind to and consume ("fix") complement proteins. 

> [!warning] Diagram Alert
> Flowchart of Complement Fixation Test showing both positive and negative test outcomes with the interaction between the test system, complement, and indicator system

#### **Principle**
The test occurs in two stages and utilizes the property of [[Complement System|complement]]. When a specific [[antigen]] binds to its corresponding Antibody, the resulting immune complex activates and fixes the complement. 
*   Because this fixation is invisible, a secondary indicator system (consisting of sheep erythrocytes and an amboceptor) is added to detect whether the complement has been consumed or is still free. 
*   **Lysis of RBCs** requires free complement. Therefore, the *absence* of haemolysis indicates a positive test (complement was fixed), while the *presence* of haemolysis indicates a negative test (complement was free).

#### **Components of the Test**
The test requires five distinct components, divided into two systems:

**1. The Test System**
*   **Antigen**: A known, standardized soluble or particulate microbial antigen.
*   **Test Serum**: The patient's sample, which is suspected of containing the specific Antibody. 
*   **Complement**: Fresh guinea pig serum is the standard source because of its high complement activity. It is titrated before the test to determine the Minimum hemolytic dose (MHD).

**2. The Indicator System**
*   **Sheep erythrocytes**: Washed red blood cells (RBCs) obtained from a sheep.
*   **Amboceptor**: Rabbit anti-erythrocyte antibody (haemolysin) raised against sheep erythrocytes. The RBCs are coated (sensitized) with this amboceptor to form the indicator system.

#### **Preparation Steps**
1.  **Inactivation of Test Serum**: The patient's serum is heated at **56°C for 30 minutes**. This crucial step destroys the heat-labile endogenous complement inherently present in the patient's serum and removes non-specific inhibitors.
2.  **Standardization of Complement**: The guinea pig serum is titrated. One unit of Minimum hemolytic dose is the smallest quantity of complement that completely lyses a fixed volume of sensitized sheep erythrocytes in a fixed time (30-60 minutes) at 37°C.

#### **Procedure**
*   **Step 1 (Fixation Phase):** A fixed amount of antigen is mixed with the inactivated test serum and a standardized amount of guinea pig complement. The mixture is incubated at 37°C (or 4°C overnight, depending on the protocol). 
    *   *If specific antibodies are present*, an immune complex forms and binds the complement.
*   **Step 2 (Indicator Phase):** The sensitized sheep erythrocytes (indicator system) are added to the mixture. The tubes are incubated again and observed for haemolysis.

#### **Interpretation of Results**

| Test Result | Presence of Antibody | Fate of Complement | Action on Indicator System | Visual Appearance |
| :--- | :--- | :--- | :--- | :--- |
| **Positive Test** | Present | Fixed by immune complex | Cannot lyse sheep erythrocytes | **No haemolysis** (RBCs settle as a button at the bottom) |
| **Negative Test** | Absent | Remains free in solution | Lyses sensitized sheep erythrocytes | **Haemolysis** (Pink/red clear solution) |

#### **Standard Controls**
Strict controls must be included in every Complement Fixation Test to ensure validity, as any non-specific fixing of complement (anti-complementary activity) will yield false results.
1.  **Antigen control**: Ensures the antigen alone is not anti-complementary.
2.  **Serum control**: Ensures the patient's serum alone is not anti-complementary.
3.  **Cell control**: Ensures the sensitized sheep erythrocytes do not undergo spontaneous haemolysis in the absence of complement.
4.  **Complement control**: Ensures the added complement is active and present in the desired correct amount.

#### **Clinical Applications**
While largely replaced by [[Enzyme-Linked Immunosorbent Assay|ELISA]] and [[PCR]] today, CFT remains diagnostically relevant for specific difficult-to-culture or atypical organisms.

*   **Wassermann test**: A classic historical non-treponemal test for [[Syphilis]].
*   **Viral infections**: Useful in testing for [[Rabies virus]], [[Poliovirus]], [[Influenza virus]], and [[Arboviruses]].
*   **[[Rickettsial diseases]]**: Diagnosis of Typhus fever and [[Q fever]].
*   **[[Atypical pneumonia]]**: Detecting antibodies against [[Mycoplasma pneumoniae]] and Chlamydia psittaci.
*   **[[Brucellosis]]**: Particularly useful for chronic cases where [[IgG]] and [[IgM]] profiles are shifting.

> **Mnemonic for CFT Applications:**
> **"C-R-A-B-S Fix Complement"**
> *   **C**hlamydia
> *   **R**ickettsia / **R**abies
> *   **A**typical pneumonia (Mycoplasma)
> *   **B**rucellosis (chronic)
> *   **S**yphilis (Wassermann test)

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
