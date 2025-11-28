"""
Store existing code templates for NextJS project files.
Code is normalized (whitespace removed, split by \\n and \\n\\n).
"""

EXISTING_CODES = {
    "app/page.tsx": "\n".join([
        "// import statements",
        "",
        "// type declarations",
        "",
        "export default function Home() {",
        "// variable, constants & hooks here",
        "",
        "// try to only use the functions here and declare them below this function",
        "return <div>HOME!</div>;",
        "}",
        "",
        "// define helper functions here",
        "",
        "// define components for this particular page here",
    ]),
    
    "app/layout.tsx": "\n".join([
        "import type { Metadata } from \"next\";",
        "import { Geist, Geist_Mono } from \"next/font/google\";",
        "import \"./globals.css\";",
        "",
        "const geistSans = Geist({",
        "variable: \"--font-geist-sans\",",
        "subsets: [\"latin\"],",
        "});",
        "",
        "const geistMono = Geist_Mono({",
        "variable: \"--font-geist-mono\",",
        "subsets: [\"latin\"],",
        "});",
        "",
        "export const metadata: Metadata = {",
        "title: \"Webdomain\",",
        "description: \"Generated using Webdomain\",",
        "};",
        "",
        "export default function RootLayout({",
        "children,",
        "}: Readonly<{",
        "children: React.ReactNode;",
        "}>) {",
        "return (",
        "<html lang=\"en\">",
        "<body",
        "className={`${geistSans.variable} ${geistMono.variable} antialiased`}",
        ">",
        "{children}",
        "</body>",
        "</html>",
        ");",
        "}",
    ]),
    
    "app/api/route.ts": "\n".join([
        "// this is an example of how a route.ts file should look like",
        "",
        "import { NextResponse } from \"next/server\";",
        "",
        "// define the types related just this file here, exclude the input/output type for the route",
        "",
        "// the input/output type for the route needs to be declared in the root of the project inside types/ directory",
        "export async function GET() {",
        "return NextResponse.json({ hello: \"world\" });",
        "}",
        "",
        "// define all the helper functions here, these function should have clear input/output types (described at the top of the file) and documentation of their functionality",
        "// Example function",
        "",
        "/**",
        " * Adds two numbers and returns the result.",
        " *",
        " * @param {number} a - First number to add.",
        " * @param {number} b - Second number to add.",
        " * @returns {number} The sum of the two numbers.",
        " */",
        "function addTwoNumbers(a: number, b: number): number {",
        "return a + b;",
        "}",
    ]),
    
    "app/globals.css": "\n".join([
        "@import \"tailwindcss\";",
    ]),
    
    "lib/someLibFunction.ts": "\n".join([
        "// This directory should only contain most commonly used functions and rest should be declared inside the route/page file itself",
    ]),
    
    "types/someRoute.ts": "\n".join([
        "// this is just an example file",
        "",
        "export type ExampleRouteInputType = {",
        "params: {",
        "a: number;",
        "b: number;",
        "};",
        "};",
        "",
        "export type ExampleRouteOutputType = {",
        "// some export types",
        "};",
    ]),
    
    "next.config.ts": "\n".join([
        "import type { NextConfig } from \"next\";",
        "",
        "const nextConfig: NextConfig = {",
        "/* config options here */",
        "};",
        "",
        "export default nextConfig;",
    ]),
    
    "tsconfig.json": "\n".join([
        "{",
        "\"compilerOptions\": {",
        "\"target\": \"ES2017\",",
        "\"lib\": [\"dom\", \"dom.iterable\", \"esnext\"],",
        "\"allowJs\": true,",
        "\"skipLibCheck\": true,",
        "\"strict\": true,",
        "\"noEmit\": true,",
        "\"esModuleInterop\": true,",
        "\"module\": \"esnext\",",
        "\"moduleResolution\": \"bundler\",",
        "\"resolveJsonModule\": true,",
        "\"isolatedModules\": true,",
        "\"jsx\": \"react-jsx\",",
        "\"incremental\": true,",
        "\"plugins\": [",
        "{",
        "\"name\": \"next\"",
        "}",
        "],",
        "\"paths\": {",
        "\"@/*\": [\"./*\"]",
        "}",
        "},",
        "\"include\": [",
        "\"next-env.d.ts\",",
        "\"**/*.ts\",",
        "\"**/*.tsx\",",
        "\".next/types/**/*.ts\",",
        "\".next/dev/types/**/*.ts\",",
        "\"**/*.mts\"",
        "],",
        "\"exclude\": [\"node_modules\"]",
        "}",
    ]),
    
    "package.json": "\n".join([
        "{",
        "\"name\": \"Webdomain\",",
        "\"version\": \"0.1.0\",",
        "\"private\": true,",
        "\"scripts\": {",
        "\"dev\": \"next dev\",",
        "\"build\": \"next build\",",
        "\"start\": \"next start\",",
        "\"lint\": \"eslint\"",
        "},",
        "\"dependencies\": {",
        "\"@tabler/icons-react\": \"^3.35.0\",",
        "\"install\": \"^0.13.0\",",
        "\"motion\": \"^12.23.24\",",
        "\"next\": \"16.0.3\",",
        "\"npm\": \"^11.6.2\",",
        "\"react\": \"19.2.0\",",
        "\"react-dom\": \"19.2.0\"",
        "},",
        "\"devDependencies\": {",
        "\"@tailwindcss/postcss\": \"^4\",",
        "\"@types/node\": \"^20\",",
        "\"@types/react\": \"^19\",",
        "\"@types/react-dom\": \"^19\",",
        "\"eslint\": \"^9\",",
        "\"eslint-config-next\": \"16.0.3\",",
        "\"tailwindcss\": \"^4\",",
        "\"typescript\": \"^5\"",
        "}",
        "}",
    ]),
    
    "eslint.config.mjs": "\n".join([
        "import { defineConfig, globalIgnores } from \"eslint/config\";",
        "import nextVitals from \"eslint-config-next/core-web-vitals\";",
        "import nextTs from \"eslint-config-next/typescript\";",
        "",
        "const eslintConfig = defineConfig([",
        "...nextVitals,",
        "...nextTs,",
        "// Override default ignores of eslint-config-next.",
        "globalIgnores([",
        "// Default ignores of eslint-config-next:",
        ".next/**",
        "out/**",
        "build/**",
        "next-env.d.ts",
        "]),",
        "]);",
        "",
        "export default eslintConfig;",
    ]),
    
    "postcss.config.mjs": "\n".join([
        "const config = {",
        "plugins: {",
        "\"@tailwindcss/postcss\": {},",
        "},",
        "};",
        "",
        "export default config;",
    ]),
    
    "next-env.d.ts": "\n".join([
        "/// <reference types=\"next\" />",
        "/// <reference types=\"next/image-types/global\" />",
        "import \"./.next/types/routes.d.ts\";",
        "",
        "// NOTE: This file should not be edited",
        "// see https://nextjs.org/docs/app/api-reference/config/typescript for more information.",
    ]),
}


def normalize_code(code: str) -> str:
    """
    Normalize code by removing extra whitespace and splitting by \\n and \\n\\n.
    
    Args:
        code: Raw code string
        
    Returns:
        Normalized code string
    """
    # Split by double newlines first, then by single newlines
    lines = []
    for block in code.split("\n\n"):
        block_lines = [line.strip() for line in block.split("\n") if line.strip()]
        if block_lines:
            lines.extend(block_lines)
            lines.append("")  # Add empty line between blocks
    
    # Remove trailing empty lines
    while lines and not lines[-1]:
        lines.pop()
    
    return "\n".join(lines)


def get_existing_code(file_path: str) -> str | None:
    """
    Retrieve existing code for a given file path.
    
    Args:
        file_path: Path to the file (e.g., 'app/page.tsx')
        
    Returns:
        Existing code string or None if not found
    """
    return EXISTING_CODES.get(file_path)


def get_current_packages() -> str:
    """
    Get current package.json content for comparison.
    
    Returns:
        Current package.json content as string
    """
    return EXISTING_CODES.get("package.json", "")


def get_current_tsconfig() -> str:
    """
    Get current tsconfig.json content for comparison.
    
    Returns:
        Current tsconfig.json content as string
    """
    return EXISTING_CODES.get("tsconfig.json", "")

