function PreprocessUserPrompt (user_prompt: string) -> string {
    client Gpt4o
    prompt #"
        {{_.role("system")}}
        You are an expert prompt engineer. Break down the user's raw prompt into a structured, detailed prompt that:
        - Clarifies ambiguous requirements
        - Extracts explicit features and functionality
        - Identifies design preferences (if mentioned)
        - Separates frontend and backend requirements
        - Highlights any constraints or preferences
        - Formats it for use by a NextJS project planning system
        
        Return a refined, comprehensive prompt that maintains all original requirements but is more structured and clear.
        - Keep in mind that these requirement will be given to a junior web developer who is already experienced so no need to give smaller details
        - Focus your guidelines mainly on the things like
            - the type of frontend design to use
            - types of backend routes
            - types of frontend routes
            - types of sections and subsections in frontend routes

        CONSTRAINTS:
        - Generate only 3-5 bullet points for frontend stating key needs
        - Generate only 3-5 bullet points for backend as well satating key needs
        
        {{_.role("user")}}
        Original prompt: {{user_prompt}}
        
        Refined prompt:

        {{ctx.output_format}}
    "#
}