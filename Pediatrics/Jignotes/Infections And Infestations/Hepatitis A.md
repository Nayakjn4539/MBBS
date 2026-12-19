---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 205
---

# Hepatitis A

**Hepatitis A** is an acute, self-limiting infectious disease of the liver caused by the **Hepatitis A virus** (HAV). It is the most common cause of **[[Acute viral Hepatitis|viral hepatitis]]** in children worldwide.

#### Epidemiology and Transmission
*   **Mode of Transmission:** The primary route of spread is the **faeco-oral route**. Outbreaks commonly occur due to the contamination of water supplies or food sources.
*   **Incubation Period:** The mean incubation period is approximately 30 days. 
*   **Period of Infectivity:** The virus is present in the blood and stool for 2-3 weeks *before* the onset of clinical symptoms and reaches its maximum infectivity about 2 weeks before the onset of **[[jaundice]]**. It persists in the stool for up to 2 weeks after disease onset.
*   **Endemicity:** In highly endemic areas, most children acquire the infection during the first year of life.

#### Clinical Features
The clinical presentation of **Hepatitis A infection** is highly dependent on the age of the patient.
*   **Infants and Young Children:** The infection is predominantly subclinical or completely asymptomatic. **Jaundice** is very rare in this age group.
*   **Older Children and Adolescents:** 
    *   **Prodromal Phase:** Typically lasts several days and is characterized by non-specific symptoms such as **fatigue**, **headache**, **malaise**, low-grade **[[fever]]**, **[[Chronic abdominal pain|abdominal pain]]**, **nausea**, **vomiting**, and significant **loss of appetite**.
    *   **Icteric Phase:** Follows the prodrome with the development of **jaundice**, dark urine (containing **[[bilirubin]]** and **urobilinogen**), and pale stools. **Pruritus** (itching) frequently accompanies the jaundice.
*   **Physical Examination:** Usually reveals a mildly enlarged, tender liver (**[[Chronic Liver Disease|hepatomegaly]]**) and, occasionally, **splenomegaly**.

> [!warning] Diagram Alert
> flowchart showing the clinical course of Hepatitis A from incubation to prodromal and icteric phases along with the timeline of viral shedding and IgM anti-HAV appearance

> **Mnemonic for Hepatitis A Features: "4 A's of Hep A"**
> *   **A**cute (Never becomes chronic)
> *   **A**limentary transmission (Faeco-oral route)
> *   **A**symptomatic in infants
> *   **A**nti-HAV IgM (Diagnostic test)

#### Diagnosis and Investigations
*   **Serology:** The gold standard for confirming acute infection is the detection of **immunoglobulin M antibody** to HAV (**IgM anti-HAV**) in the serum. 
*   **Liver Function Tests (LFTs):** Serum **aminotransferase values** (**[[Alanine transaminase|ALT]]** and **[[Aspartate transaminase|AST]]**) are markedly elevated, often reaching 20 to 100 times the upper limit of normal. These levels typically decrease rapidly within the first 2 to 3 weeks.

#### Complications
*   Unlike Hepatitis B or C, Hepatitis A does *not* lead to **chronic hepatitis**, **cirrhosis**, or a chronic carrier state. 
*   In about 15% of cases, patients may experience a prolonged or relapsing illness that can last for 6 to 9 months.
*   **Fulminant hepatic failure** is a very rare but severe complication.

#### Management
*   The treatment is entirely supportive as the illness is self-limiting. Most patients recover fully.
*   Management includes adequate rest, maintenance of hydration, and ensuring adequate **nutrition**.
*   Avoidance of hepatotoxic drugs (like high-dose paracetamol) is crucial.

#### Prevention and Prophylaxis
**1. General Hygiene Measures:**
*   Strict hand-washing and improved sanitation.
*   When travelling to endemic areas: drinking sealed bottled water, avoiding ice in drinks, and avoiding uncooked shellfish, raw vegetables, or salads.

**2. Active Immunization:**
*   **[[Hepatitis A vaccine]]**: Both killed and live-attenuated vaccines are available, though the killed vaccine is generally preferred. 
*   **Dose & Route**: Given as 720 units/dose (0.5 mL) via **intramuscular injection** or **subcutaneous injection**.
*   **Schedule**: 2 doses administered 6 months apart, starting after 1 year of age. It provides roughly 95% efficacy.
*   **Indications for Vaccine:** Travellers to high-risk areas, children with pre-existing **chronic liver disease** (e.g., chronic Hepatitis B or C), and for preventing secondary cases in close contacts.

**3. Post-Exposure Prophylaxis:**
*   The **Hepatitis A vaccine** is given to close contacts within 7 days of disease onset in the primary case.
*   **Normal immunoglobulin** (0.02-0.04 mL/kg IM) is no longer routinely recommended for standard post-exposure prophylaxis but is reserved for **immunocompromised patients** whose antibody response to the vaccine might be inadequate.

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
