import json
import asyncio
from e2b import AsyncSandbox
from datetime import datetime
from typing import List, Union, Dict, Any
from lib.utils.api_key import get_e2b_api_key
from lib.utils.exec_command import PycodeString
from lib.utils.schemas import RunCommandResult, ContainerInfo

template_alias = "webdomain-nodejs-starter"
timeout = 3600
allow_internet_access = True
host_port = 3000
pycode_string = PycodeString()

class E2BContainer:
    """
    handles all the virtual container logic for giving a live url to user    
    """
    def __init__(self):
        self.container_info: Union[ContainerInfo, None] = None
        self.container: Union[AsyncSandbox, None] = None

    async def create_container(self) -> Union[ContainerInfo, None]:
        """
        creates an E2B container and returns info
        """
        api_key = get_e2b_api_key()

        if self.container:
            try:
                await self.container.kill()
            except Exception as e:
                print("error killing the existing container", e)
                self.container = None

        try:
            self.container = await AsyncSandbox.create(
                template = template_alias,
                api_key = api_key,
                timeout = timeout,
                allow_internet_access = allow_internet_access
            )

            info = await self.container.get_info()
            host = self.container.get_host(host_port)
            url = f"https://{host}"

            self.container_info = {
                "id": info.sandbox_id,
                "host_url": url,
                "created_at": datetime.now()
            }

            print("✅ E2B container created successfully")

            return self.container_info
        except Exception as e:
            print("❗️ Error generating new container: ", e)
            return None

    async def terminate_container(self) -> None:
        """
        terminates current sandbox
        """
        if self.container:
            try:
                await self.container.kill()

                print(f"✅ sandbox termination successful: {self.container_info['id']}")
                self.container = None
                self.container_info = None

                return None
            except Exception as e:
                print("error encountered during container termination: ", e)
                self.container = None
                self.container_info = None

                return None

        else:
            print("⚠️ No sandbox to terminate")
            return None

    async def run_command(self, command: str, path: str = "") -> Union[RunCommandResult, None]:
        if not self.container:
            print("⚠️ container not found")
            return None

        try:
            # default to /app if no path is provided
            if not path:
                path = "/app"
            full_command = f"cd {path} && {command}"
            result = await self.container.commands.run(full_command)
            
            output = result.stdout if result.stdout else ""
            stderr = result.stderr if result.stderr else ""
            exit_code = result.exit_code

            return {
                "std_out": output,
                "std_err": stderr,
                "exit_code": exit_code,
                "success": exit_code == 0
            }

        except Exception as e:
            print(f"❗️ error running command {command}: ", e)
            return None

    async def write_file(self, path: str, content: str) -> None:
        if not self.container:
            print("⚠️ container not found")
            return None

        # use absolute path if provided, otherwise use /app
        full_path = path if path.startswith('/') else f"/app/{path}"

        try:
            await self.container.files.write(path=full_path, content=content)
            print(f"✓ Written: {full_path}")
            return None

        except Exception as e:
            raise RuntimeError(f"error occured while writing to file {full_path}: {e}")

    async def read_file(self, path) -> Union[str, None]:
        if not self.container:
            print("⚠️ container not found")
            return None

        # use absolute path if provided, otherwise use /app
        full_path = path if path.startswith('/') else f"/app/{path}"

        try:
            file_content = await self.container.files.read(path=full_path)
            return file_content.decode('utf-8') if isinstance(file_content, bytes) else file_content

        except Exception as e:
            raise RuntimeError(f"error reading file {full_path}: {e}")

    async def list_files(self, dir: str = "/app") -> Union[list[str], None]:
        if not self.container:
            print("⚠️ container not found")
            return None

        try:
            files = await self.container.files.list(dir)
            return [f.name for f in files] if files else []
            
        except Exception as e:
            raise RuntimeError(f"error listing files at {dir}: {e}")
    
    async def install_packages(self, packages: list[str]) -> Union[RunCommandResult, None]:
        if not self.container:
            print("⚠️ container not found")
            return None
        
        command_parts = ["npm", "install", "--legacy-peer-deps"] + packages
        command = " ".join(command_parts)
        
        return await self.run_command(command, path="/app")

    async def is_alive(self) -> bool:
        if not self.container:
            return False
        try:
            result = await self.container.commands.run("echo test")
            return result.exit_code == 0
        except Exception:
            return False